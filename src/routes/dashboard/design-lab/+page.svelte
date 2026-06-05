<script lang="ts">
  import {
    Ban,
    Clipboard,
    Code2,
    CopyCheck,
    Eye,
    Loader2,
    Monitor,
    RotateCcw,
    Smartphone,
    Sparkles,
    Tablet
  } from '@lucide/svelte';
  import { consumeSseResponse, postJsonStream } from '$lib/ai/stream';
  import { sanitizeHtmlFragment } from '$lib/ai/htmlSanitizer';
  import type { StreamEvent } from '$lib/ai/types';

  const examples = [
    'Create a responsive glassmorphism internship landing-page hero using Tailwind CSS with a headline, supporting paragraph, primary CTA, secondary CTA and student analytics card.',
    'Create a compact dashboard summary for internship reviewers with three metric tiles, a candidate queue, and a highlighted human-review notice.',
    'Create a mobile-first candidate success panel with a progress timeline, accessible CTAs, and premium dark surfaces.'
  ];

  const previewCss = `
    :root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#050505;color:#f5f5f0;font-family:Inter,ui-sans-serif,system-ui,sans-serif}
    .p-4{padding:1rem}.p-6{padding:1.5rem}.p-8{padding:2rem}.px-4{padding-left:1rem;padding-right:1rem}.py-3{padding-top:.75rem;padding-bottom:.75rem}
    .min-h-screen{min-height:100vh}.grid{display:grid}.flex{display:flex}.items-center{align-items:center}.justify-center{justify-content:center}.justify-between{justify-content:space-between}.gap-2{gap:.5rem}.gap-4{gap:1rem}.gap-6{gap:1.5rem}.space-y-4>*+*{margin-top:1rem}.space-y-6>*+*{margin-top:1.5rem}
    .rounded-lg,.rounded-xl,.rounded-2xl{border-radius:.5rem}.rounded-full{border-radius:9999px}.border{border:1px solid rgba(255,255,255,.12)}.bg-white\\/10{background:rgba(255,255,255,.1)}.bg-white\\/5{background:rgba(255,255,255,.05)}.bg-black\\/40{background:rgba(0,0,0,.4)}
    .text-white{color:#fff}.text-slate-300{color:#cbd5e1}.text-slate-400{color:#94a3b8}.text-amber-200{color:#fde68a}.text-amber-300{color:#fcd34d}.bg-amber-300{background:#fcd34d}.text-black{color:#000}
    .text-sm{font-size:.875rem}.text-lg{font-size:1.125rem}.text-xl{font-size:1.25rem}.text-2xl{font-size:1.5rem}.text-4xl{font-size:2.25rem}.font-bold{font-weight:700}.font-black{font-weight:900}.leading-tight{line-height:1.1}.leading-relaxed{line-height:1.625}
    .max-w-6xl{max-width:72rem}.mx-auto{margin-left:auto;margin-right:auto}.w-full{width:100%}.shadow-2xl{box-shadow:0 25px 50px -12px rgba(0,0,0,.6)}.backdrop-blur-xl{backdrop-filter:blur(24px)}
    button,a{border-radius:.5rem}a,button{outline:none}a:focus-visible,button:focus-visible{box-shadow:0 0 0 2px #d6b981}
    @media(min-width:768px){.md\\:grid-cols-2{grid-template-columns:repeat(2,minmax(0,1fr))}.md\\:text-6xl{font-size:3.75rem}.md\\:p-10{padding:2.5rem}}
  `;

  let prompt = $state(examples[0]);
  let device = $state<'desktop' | 'tablet' | 'mobile'>('desktop');
  let viewMode = $state<'preview' | 'code'>('preview');
  let rawHtml = $state('');
  let sanitisedHtml = $state('');
  let latestValidPreview = $state('<section class="p-8"><h1 class="text-4xl font-black">Preview ready</h1><p class="text-slate-300">Generate a design to inspect it here.</p></section>');
  let warnings = $state<string[]>([]);
  let isGenerating = $state(false);
  let errorMessage = $state('');
  let copied = $state(false);
  let abortController = $state<AbortController | null>(null);
  let requestVersion = 0;
  let lastPreviewUpdate = 0;

  let viewportClass = $derived(
    device === 'mobile' ? 'max-w-[390px]' : device === 'tablet' ? 'max-w-[760px]' : 'max-w-full'
  );
  let iframeSrcdoc = $derived(`<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src https: data:; style-src 'unsafe-inline'; font-src 'none'; connect-src 'none'; frame-src 'none'; base-uri 'none'; form-action 'none'">
    <style>${previewCss}</style>
  </head>
  <body>
    <main>${latestValidPreview}</main>
  </body>
</html>`);

  function applyStreamEvent(event: StreamEvent, version: number) {
    if (version !== requestVersion) return;
    if (event.event === 'chunk') {
      const text = typeof event.data.text === 'string' ? event.data.text : '';
      rawHtml += text;
      const serverHtml = typeof event.data.sanitised_html === 'string' ? event.data.sanitised_html : '';
      const serverWarnings = Array.isArray(event.data.warnings) ? event.data.warnings.filter((item): item is string => typeof item === 'string') : [];
      const local = sanitizeHtmlFragment(serverHtml || rawHtml);
      sanitisedHtml = local.html;
      warnings = Array.from(new Set([...serverWarnings, ...local.warnings]));
      const now = performance.now();
      if (sanitisedHtml.trim() && now - lastPreviewUpdate > 150) {
        latestValidPreview = sanitisedHtml;
        lastPreviewUpdate = now;
      }
    }
    if (event.event === 'summary') {
      const html = typeof event.data.sanitised_html === 'string' ? event.data.sanitised_html : sanitisedHtml;
      const local = sanitizeHtmlFragment(html);
      sanitisedHtml = local.html;
      if (sanitisedHtml.trim()) latestValidPreview = sanitisedHtml;
      warnings = Array.from(new Set([...warnings, ...local.warnings]));
    }
    if (event.event === 'error') {
      errorMessage = typeof event.data.message === 'string' ? event.data.message : 'The design stream failed.';
    }
  }

  async function generateDesign() {
    if (prompt.trim().length < 20) return;
    stopGeneration(false);
    const version = ++requestVersion;
    const controller = new AbortController();
    abortController = controller;
    rawHtml = '';
    sanitisedHtml = '';
    warnings = [];
    errorMessage = '';
    copied = false;
    isGenerating = true;

    try {
      const response = await postJsonStream(
        '/api/ai/design/stream',
        {
          prompt,
          device,
          client_request_id: `design-${version}`
        },
        controller.signal
      );
      await consumeSseResponse(
        response,
        {
          onEvent: (event) => applyStreamEvent(event, version),
          onError: (error) => {
            if (version === requestVersion) errorMessage = error.message;
          },
          onDone: () => {
            if (version === requestVersion) isGenerating = false;
          }
        },
        controller.signal
      );
    } catch (error) {
      if (!controller.signal.aborted) {
        errorMessage = error instanceof Error ? error.message : 'The design stream failed.';
      }
    } finally {
      if (version === requestVersion) {
        isGenerating = false;
        abortController = null;
      }
    }
  }

  function stopGeneration(markCancelled = true) {
    abortController?.abort();
    abortController = null;
    isGenerating = false;
    if (markCancelled) errorMessage = 'Generation stopped.';
  }

  function resetDesign() {
    stopGeneration(false);
    rawHtml = '';
    sanitisedHtml = '';
    warnings = [];
    errorMessage = '';
    latestValidPreview = '<section class="p-8"><h1 class="text-4xl font-black">Preview ready</h1><p class="text-slate-300">Generate a design to inspect it here.</p></section>';
  }

  async function copyCode() {
    const code = sanitisedHtml || rawHtml;
    if (!code.trim()) return;
    await navigator.clipboard.writeText(code);
    copied = true;
    setTimeout(() => (copied = false), 1400);
  }
</script>

<svelte:head>
  <title>Design Lab | IMICRONS</title>
</svelte:head>

<section class="flex min-h-[calc(100vh-11rem)] flex-col gap-5">
  <div>
    <p class="text-sm font-semibold uppercase tracking-[0.18em] text-[#D6B981]">Interactive layout design lab</p>
    <h2 class="mt-3 text-3xl font-black tracking-tight text-white sm:text-4xl">Generate, sanitise, and preview HTML safely</h2>
    <p class="mt-3 max-w-3xl text-sm leading-6 text-[#A3A3A3]">The model output is treated as untrusted. Raw HTML, sanitised preview HTML, and the latest valid preview are kept separate.</p>
  </div>

  <div class="rounded-md border border-white/10 bg-white/[0.035] p-4">
    <div class="grid gap-3 lg:grid-cols-[minmax(0,1fr)_220px_auto]">
      <label class="block">
        <span class="sr-only">Design prompt</span>
        <textarea
          bind:value={prompt}
          class="min-h-24 w-full rounded-md border border-white/10 bg-black/35 px-4 py-3 text-sm leading-6 text-white outline-none placeholder:text-[#737373] focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
          placeholder="Describe the layout to generate..."
        ></textarea>
      </label>
      <label class="block">
        <span class="sr-only">Example prompt</span>
        <select
          class="h-11 w-full rounded-md border border-white/10 bg-black/35 px-3 text-sm text-white outline-none focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
          onchange={(event) => (prompt = (event.currentTarget as HTMLSelectElement).value)}
        >
          {#each examples as example}
            <option value={example}>{example.slice(0, 58)}...</option>
          {/each}
        </select>
      </label>
      <div class="flex flex-wrap gap-2 lg:justify-end">
        <button class="inline-flex min-h-11 items-center gap-2 rounded-md bg-[#D6B981] px-4 text-sm font-black text-black hover:bg-[#F5E6C8] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#F5E6C8] disabled:bg-white/10 disabled:text-[#737373]" onclick={generateDesign} disabled={isGenerating}>
          {#if isGenerating}<Loader2 size={16} class="animate-spin" />{:else}<Sparkles size={16} />{/if}
          Generate
        </button>
        <button class="inline-flex min-h-11 items-center gap-2 rounded-md border border-white/10 px-4 text-sm font-semibold text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" onclick={() => stopGeneration()} disabled={!isGenerating}>
          <Ban size={16} /> Stop
        </button>
        <button class="rounded-md border border-white/10 p-3 text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" aria-label="Reset" onclick={resetDesign}>
          <RotateCcw size={16} />
        </button>
      </div>
    </div>

    <div class="mt-4 flex flex-wrap items-center justify-between gap-3">
      <div class="flex rounded-md border border-white/10 bg-black/25 p-1">
        <button class="inline-flex min-h-9 items-center gap-2 rounded px-3 text-sm {device === 'desktop' ? 'bg-white/10 text-white' : 'text-[#A3A3A3]'}" onclick={() => (device = 'desktop')}><Monitor size={15} /> Desktop</button>
        <button class="inline-flex min-h-9 items-center gap-2 rounded px-3 text-sm {device === 'tablet' ? 'bg-white/10 text-white' : 'text-[#A3A3A3]'}" onclick={() => (device = 'tablet')}><Tablet size={15} /> Tablet</button>
        <button class="inline-flex min-h-9 items-center gap-2 rounded px-3 text-sm {device === 'mobile' ? 'bg-white/10 text-white' : 'text-[#A3A3A3]'}" onclick={() => (device = 'mobile')}><Smartphone size={15} /> Mobile</button>
      </div>
      <div class="flex gap-2">
        <button class="inline-flex min-h-9 items-center gap-2 rounded-md border border-white/10 px-3 text-sm {viewMode === 'preview' ? 'bg-white/10 text-white' : 'text-[#A3A3A3]'}" onclick={() => (viewMode = 'preview')}><Eye size={15} /> Preview</button>
        <button class="inline-flex min-h-9 items-center gap-2 rounded-md border border-white/10 px-3 text-sm {viewMode === 'code' ? 'bg-white/10 text-white' : 'text-[#A3A3A3]'}" onclick={() => (viewMode = 'code')}><Code2 size={15} /> Code</button>
        <button class="inline-flex min-h-9 items-center gap-2 rounded-md border border-white/10 px-3 text-sm text-white hover:bg-white/10 focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]" onclick={copyCode}>
          {#if copied}<CopyCheck size={15} /> Copied{:else}<Clipboard size={15} /> Copy{/if}
        </button>
      </div>
    </div>
  </div>

  {#if errorMessage}
    <div class="rounded-md border border-amber-300/25 bg-amber-500/10 px-4 py-3 text-sm text-amber-100" role="alert">{errorMessage}</div>
  {/if}
  {#if warnings.length}
    <div class="rounded-md border border-[#D6B981]/20 bg-[#D6B981]/10 px-4 py-3 text-sm text-[#F5E6C8]">
      Sanitisation warnings: {warnings.join(' ')}
    </div>
  {/if}

  <div class="grid flex-1 grid-cols-1 gap-5 lg:grid-cols-[minmax(0,0.9fr)_minmax(0,1.1fr)]">
    <section class="flex min-h-[540px] flex-col overflow-hidden rounded-md border border-white/10 bg-white/[0.035] {viewMode === 'preview' ? 'hidden lg:flex' : 'flex'}">
      <div class="border-b border-white/10 px-4 py-3">
        <h3 class="text-base font-bold text-white">Generated HTML</h3>
        <p class="text-xs text-[#A3A3A3]">Raw streamed output is preserved; preview uses sanitised HTML.</p>
      </div>
      <textarea
        readonly
        value={rawHtml || '<!-- Generated HTML will appear here. -->'}
        class="min-h-0 flex-1 resize-none bg-black/35 p-4 font-mono text-xs leading-5 text-[#F5E6C8] outline-none"
        aria-label="Generated HTML code"
      ></textarea>
    </section>

    <section class="flex min-h-[540px] flex-col overflow-hidden rounded-md border border-white/10 bg-white/[0.035] {viewMode === 'code' ? 'hidden lg:flex' : 'flex'}">
      <div class="flex items-center justify-between border-b border-white/10 px-4 py-3">
        <div>
          <h3 class="text-base font-bold text-white">Sandboxed preview</h3>
          <p class="text-xs text-[#A3A3A3]">No same-origin permission, no scripts, no forms, no external frames.</p>
        </div>
        {#if isGenerating}
          <span class="inline-flex items-center gap-2 rounded-md border border-[#D6B981]/25 bg-[#D6B981]/10 px-3 py-2 text-xs font-semibold text-[#F5E6C8]"><Loader2 size={14} class="animate-spin" /> Streaming</span>
        {/if}
      </div>
      <div class="flex min-h-0 flex-1 justify-center overflow-auto bg-black/30 p-4">
        <iframe
          title="Sanitised design preview"
          class="h-full min-h-[500px] w-full rounded-md border border-white/10 bg-[#050505] transition-all {viewportClass}"
          sandbox=""
          srcdoc={iframeSrcdoc}
        ></iframe>
      </div>
    </section>
  </div>
</section>
