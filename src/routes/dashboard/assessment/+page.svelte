<script lang="ts">
  import { onMount } from 'svelte';
  import {
    AlertTriangle,
    Ban,
    CheckCircle2,
    ClipboardList,
    Eraser,
    Loader2,
    Play,
    RotateCcw,
    Sparkles
  } from '@lucide/svelte';
  import { consumeSseResponse, postJsonStream } from '$lib/ai/stream';
  import { buildRunnerSrcdoc, type RunnerLanguage } from '$lib/ai/sandboxRunner';
  import type { FeedbackEntry, StreamEvent } from '$lib/ai/types';

  const starterCode = `function validateInternshipApplication(profile) {
  if (!profile.skills.length) {
    return { eligible: false, reason: 'Add project skills first' };
  }

  return {
    eligible: profile.skills.includes('javascript'),
    nextStep: 'human-review'
  };
}`;

  let code = $state(starterCode);
  let language = $state<RunnerLanguage>('javascript');
  let challengeId = $state('internship-profile-validator');
  let feedback = $state<FeedbackEntry[]>([]);
  let runOutput = $state<Array<{ id: string; type: 'log' | 'warn' | 'error' | 'done'; message: string }>>([]);
  let isStreaming = $state(false);
  let autosaveStatus = $state('Saved locally');
  let streamError = $state('');
  let analysisMode = $state<'auto' | 'manual'>('auto');
  let debounceTimer: ReturnType<typeof setTimeout> | null = null;
  let lastSubmittedHash = $state('');
  let requestVersion = 0;
  let abortController = $state<AbortController | null>(null);
  let runnerSrcdoc = $state('');
  let runnerFrame = $state<HTMLIFrameElement | null>(null);
  let activeRunId = $state('');
  let runTimer: ReturnType<typeof setTimeout> | null = null;

  let codeLines = $derived(code.split('\n'));
  let supportedRuntime = $derived(language === 'javascript' || language === 'html' || language === 'css');

  function stableHash(value: string) {
    let hash = 0;
    for (let index = 0; index < value.length; index += 1) {
      hash = (hash * 31 + value.charCodeAt(index)) >>> 0;
    }
    return `${language}:${challengeId}:${hash}`;
  }

  function feedbackEntry(event: StreamEvent): FeedbackEntry {
    const data = event.data;
    const severity = data.severity === 'warning' || data.severity === 'error' ? data.severity : 'info';
    return {
      id: `${event.event}-${Date.now()}-${Math.random().toString(16).slice(2)}`,
      event: event.event,
      severity,
      category: typeof data.category === 'string' ? data.category : event.event,
      title: typeof data.title === 'string' ? data.title : event.event,
      message: typeof data.message === 'string' ? data.message : JSON.stringify(data),
      timestamp: new Date().toLocaleTimeString()
    };
  }

  function scheduleAnalysis() {
    autosaveStatus = 'Saved locally';
    if (analysisMode !== 'auto') return;
    if (debounceTimer) clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      void startAnalysis('auto');
    }, 850);
  }

  async function startAnalysis(trigger: 'auto' | 'manual') {
    if (code.trim().length < 20) return;
    const hash = stableHash(code);
    if (trigger === 'auto' && hash === lastSubmittedHash) return;
    if (isStreaming) stopAnalysis();

    const version = ++requestVersion;
    const controller = new AbortController();
    abortController = controller;
    lastSubmittedHash = hash;
    isStreaming = true;
    streamError = '';
    feedback = trigger === 'manual' ? [] : feedback;

    try {
      const response = await postJsonStream(
        '/api/ai/assessment/stream',
        {
          code,
          language,
          challenge_id: challengeId,
          client_request_id: `assessment-${version}`
        },
        controller.signal
      );
      await consumeSseResponse(
        response,
        {
          onEvent: (event) => {
            if (version !== requestVersion) return;
            if (event.event === 'suggestion' || event.event === 'diagnostic' || event.event === 'summary' || event.event === 'error') {
              feedback = [...feedback.slice(-80), feedbackEntry(event)];
            }
            if (event.event === 'error') streamError = feedbackEntry(event).message;
          },
          onError: (error) => {
            if (version === requestVersion) streamError = error.message;
          },
          onDone: () => {
            if (version === requestVersion) isStreaming = false;
          }
        },
        controller.signal
      );
    } catch (error) {
      if (!controller.signal.aborted) {
        streamError = error instanceof Error ? error.message : 'The AI analysis stream failed.';
      }
    } finally {
      if (version === requestVersion) {
        isStreaming = false;
        abortController = null;
      }
    }
  }

  function stopAnalysis() {
    requestVersion += 1;
    abortController?.abort();
    abortController = null;
    isStreaming = false;
    feedback = [
      ...feedback,
      {
        id: `cancelled-${Date.now()}`,
        event: 'cancelled',
        severity: 'warning',
        category: 'stream',
        title: 'Generation stopped',
        message: 'The current AI feedback request was cancelled.',
        timestamp: new Date().toLocaleTimeString()
      }
    ];
  }

  function resetCode() {
    code = starterCode;
    lastSubmittedHash = '';
    autosaveStatus = 'Saved locally';
  }

  function clearConsole() {
    feedback = [];
    streamError = '';
  }

  function runCode() {
    runOutput = [];
    activeRunId = `run-${Date.now()}-${Math.random().toString(16).slice(2)}`;
    runnerSrcdoc = buildRunnerSrcdoc(code, language, activeRunId);
    if (runTimer) clearTimeout(runTimer);
    runTimer = setTimeout(() => {
      runOutput = [
        ...runOutput,
        {
          id: `timeout-${Date.now()}`,
          type: 'error',
          message: 'Runtime stopped after the safety timeout.'
        }
      ];
      runnerSrcdoc = '';
    }, 2500);
  }

  onMount(() => {
    const handleMessage = (event: MessageEvent) => {
      if (!runnerFrame?.contentWindow || event.source !== runnerFrame.contentWindow) return;
      const data = event.data as { source?: unknown; runId?: unknown; type?: unknown; message?: unknown };
      if (data.source !== 'imicrons-runner' || data.runId !== activeRunId) return;
      if (data.type !== 'log' && data.type !== 'warn' && data.type !== 'error' && data.type !== 'done') return;
      runOutput = [
        ...runOutput.slice(-40),
        {
          id: `${String(data.type)}-${Date.now()}-${Math.random().toString(16).slice(2)}`,
          type: data.type,
          message: typeof data.message === 'string' ? data.message.slice(0, 1200) : ''
        }
      ];
      if (data.type === 'done' && runTimer) {
        clearTimeout(runTimer);
        runTimer = null;
      }
    };
    window.addEventListener('message', handleMessage);
    return () => {
      window.removeEventListener('message', handleMessage);
      if (runTimer) clearTimeout(runTimer);
      if (debounceTimer) clearTimeout(debounceTimer);
      abortController?.abort();
    };
  });
</script>

<svelte:head>
  <title>Coding Assessment | IMICRONS</title>
</svelte:head>

<section class="flex min-h-[calc(100vh-11rem)] flex-col gap-5">
  <div class="flex flex-col gap-4 lg:flex-row lg:items-end lg:justify-between">
    <div>
      <p class="text-sm font-semibold uppercase tracking-[0.18em] text-[#D6B981]">Real-time coding assessment</p>
      <h2 class="mt-3 text-3xl font-black tracking-tight text-white sm:text-4xl">Workspace with bounded runtime and streamed AI feedback</h2>
      <p class="mt-3 max-w-3xl text-sm leading-6 text-[#A3A3A3]">AI feedback is separate from actual code execution. Runtime support is sandboxed for JavaScript, HTML, and CSS.</p>
    </div>
    <div class="flex flex-wrap gap-2">
      <label class="inline-flex items-center gap-2 rounded-md border border-white/10 bg-white/[0.035] px-3 py-2 text-sm text-[#DADADA]">
        <input type="checkbox" checked={analysisMode === 'auto'} onchange={(event) => (analysisMode = (event.currentTarget as HTMLInputElement).checked ? 'auto' : 'manual')} />
        Auto analyse
      </label>
      <button class="inline-flex min-h-10 items-center gap-2 rounded-md border border-white/10 px-3 text-sm font-semibold text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" onclick={() => startAnalysis('manual')} disabled={isStreaming}>
        <Sparkles size={16} /> Analyse
      </button>
      <button class="inline-flex min-h-10 items-center gap-2 rounded-md border border-white/10 px-3 text-sm font-semibold text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" onclick={stopAnalysis} disabled={!isStreaming}>
        <Ban size={16} /> Stop
      </button>
    </div>
  </div>

  <div class="grid flex-1 grid-cols-1 gap-5 md:grid-cols-2">
    <section class="flex min-h-[620px] flex-col overflow-hidden rounded-md border border-white/10 bg-white/[0.035]">
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-white/10 px-4 py-3">
        <div>
          <h3 class="text-base font-bold text-white">Challenge</h3>
          <p class="text-xs text-[#A3A3A3]">Validate internship profile eligibility without making hiring decisions.</p>
        </div>
        <div class="flex gap-2">
          <select bind:value={language} class="h-10 rounded-md border border-white/10 bg-black/40 px-3 text-sm text-white outline-none focus:ring-2 focus:ring-[#D6B981]">
            <option value="javascript">JavaScript</option>
            <option value="typescript">TypeScript</option>
            <option value="html">HTML</option>
            <option value="css">CSS</option>
          </select>
          <button class="rounded-md border border-white/10 p-2 text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" aria-label="Reset code" onclick={resetCode}>
            <RotateCcw size={17} />
          </button>
        </div>
      </div>

      <div class="grid min-h-0 flex-1 grid-cols-[3rem_minmax(0,1fr)] overflow-hidden">
        <div class="select-none overflow-hidden border-r border-white/10 bg-black/30 px-2 py-4 text-right font-mono text-xs leading-6 text-[#737373]">
          {#each codeLines as _, index}
            <div>{index + 1}</div>
          {/each}
        </div>
        <textarea
          bind:value={code}
          oninput={scheduleAnalysis}
          spellcheck="false"
          class="min-h-full resize-none bg-black/20 px-4 py-4 font-mono text-sm leading-6 text-[#F5E6C8] outline-none placeholder:text-[#737373] focus:bg-black/30"
          aria-label="Code editor"
        ></textarea>
      </div>

      <div class="border-t border-white/10 p-4">
        <div class="flex flex-wrap items-center justify-between gap-3">
          <p class="text-xs text-[#A3A3A3]">{autosaveStatus} · Ctrl/Cmd + Enter runs analysis manually.</p>
          <div class="flex gap-2">
            <button class="inline-flex min-h-10 items-center gap-2 rounded-md bg-[#D6B981] px-4 text-sm font-black text-black hover:bg-[#F5E6C8] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#F5E6C8]" onclick={runCode}>
              <Play size={16} /> Run
            </button>
            <button class="inline-flex min-h-10 items-center gap-2 rounded-md border border-white/10 px-4 text-sm font-semibold text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" onclick={() => startAnalysis('manual')}>
              <ClipboardList size={16} /> Analyse
            </button>
          </div>
        </div>
        <div class="mt-3 rounded-md border border-white/10 bg-black/25 p-3">
          <div class="flex items-center gap-2 text-sm font-bold text-white">
            {#if supportedRuntime}<CheckCircle2 size={16} class="text-emerald-300" />{:else}<AlertTriangle size={16} class="text-amber-300" />{/if}
            Runtime results
          </div>
          <div class="mt-2 max-h-32 overflow-y-auto font-mono text-xs leading-5 text-[#DADADA]">
            {#if runOutput.length}
              {#each runOutput as item}
                <p class={item.type === 'error' ? 'text-red-200' : item.type === 'warn' ? 'text-amber-200' : 'text-[#DADADA]'}>[{item.type}] {item.message}</p>
              {/each}
            {:else}
              <p class="text-[#737373]">No runtime output yet.</p>
            {/if}
          </div>
        </div>
      </div>
    </section>

    <section class="flex min-h-[620px] flex-col overflow-hidden rounded-md border border-white/10 bg-white/[0.035]">
      <div class="flex items-center justify-between gap-3 border-b border-white/10 px-4 py-3">
        <div>
          <h3 class="text-base font-bold text-white">AI feedback console</h3>
          <p class="text-xs text-[#A3A3A3]">Diagnostics stream here after debounce or manual analysis.</p>
        </div>
        <div class="flex gap-2">
          {#if isStreaming}
            <span class="inline-flex items-center gap-2 rounded-md border border-[#D6B981]/25 bg-[#D6B981]/10 px-3 py-2 text-xs font-semibold text-[#F5E6C8]"><Loader2 size={14} class="animate-spin" /> Streaming</span>
          {/if}
          <button class="rounded-md border border-white/10 p-2 text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" aria-label="Clear console" onclick={clearConsole}>
            <Eraser size={17} />
          </button>
        </div>
      </div>

      {#if streamError}
        <div class="border-b border-red-400/20 bg-red-500/10 px-4 py-3 text-sm text-red-100" role="alert">{streamError}</div>
      {/if}

      <div class="min-h-0 flex-1 space-y-3 overflow-y-auto p-4">
        {#if feedback.length}
          {#each feedback as item}
            <article class="rounded-md border border-white/10 bg-black/25 p-3">
              <div class="flex items-start justify-between gap-3">
                <div>
                  <p class="text-sm font-bold text-white">{item.title}</p>
                  <p class="mt-1 text-xs uppercase tracking-[0.16em] text-[#737373]">{item.category} · {item.timestamp}</p>
                </div>
                <span class="rounded-md px-2 py-1 text-xs font-bold {item.severity === 'error' ? 'bg-red-500/15 text-red-200' : item.severity === 'warning' ? 'bg-amber-500/15 text-amber-200' : 'bg-white/10 text-[#DADADA]'}">{item.severity}</span>
              </div>
              <p class="mt-3 whitespace-pre-wrap text-sm leading-6 text-[#DADADA]">{item.message}</p>
            </article>
          {/each}
        {:else}
          <div class="flex h-full min-h-72 items-center justify-center rounded-md border border-dashed border-white/15 p-8 text-center">
            <div>
              <Sparkles class="mx-auto h-9 w-9 text-[#D6B981]" />
              <p class="mt-4 text-base font-bold text-white">Awaiting analysis</p>
              <p class="mt-2 max-w-sm text-sm leading-6 text-[#A3A3A3]">No requests are sent on every keystroke. Debounce, content hashing, cancellation, and stale response checks are active.</p>
            </div>
          </div>
        {/if}
      </div>
    </section>
  </div>

  <iframe bind:this={runnerFrame} title="Isolated assessment runner" class="hidden" sandbox="allow-scripts" srcdoc={runnerSrcdoc}></iframe>
</section>

<svelte:window
  onkeydown={(event) => {
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
      event.preventDefault();
      void startAnalysis('manual');
    }
  }}
/>
