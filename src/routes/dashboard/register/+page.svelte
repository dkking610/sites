<script lang="ts">
  import {
    AlertTriangle,
    CheckCircle2,
    FileText,
    Loader2,
    ShieldCheck,
    Trash2,
    UploadCloud
  } from '@lucide/svelte';
  import { postForm, ApiRequestError } from '$lib/ai/api';
  import { candidateAcceptAttribute, validateCandidateFiles } from '$lib/ai/fileValidation';
  import type { CandidateScorecard, ScreeningResponse } from '$lib/ai/types';

  let files = $state<File[]>([]);
  let resumeText = $state('');
  let portfolioUrl = $state('');
  let githubUrl = $state('');
  let consent = $state(false);
  let isDragging = $state(false);
  let status = $state<'idle' | 'validating' | 'uploading' | 'analysing' | 'completed' | 'error'>('idle');
  let validationErrors = $state<string[]>([]);
  let errorMessage = $state('');
  let requestId = $state('');
  let scorecard = $state<CandidateScorecard | null>(null);
  let sources = $state<ScreeningResponse['source_summaries']>([]);
  let correctionNote = $state('');
  let reviewerDecision = $state<'pending' | 'needs_more_info' | 'approved_for_review' | 'not_a_fit'>('pending');
  let reviewerNotes = $state('');
  let fileInput = $state<HTMLInputElement | null>(null);

  const statusCopy: Record<typeof status, string> = {
    idle: 'Ready for candidate material.',
    validating: 'Validating files and consent.',
    uploading: 'Uploading selected material.',
    analysing: 'Extracting text and generating AI-assisted profile summary.',
    completed: 'Analysis completed. Human review is still required.',
    error: 'The analysis can be retried after fixing the issue.'
  };

  function addFiles(fileList: FileList | null) {
    if (!fileList) return;
    const result = validateCandidateFiles(files, Array.from(fileList));
    files = result.accepted;
    validationErrors = result.errors;
  }

  function removeFile(index: number) {
    files = files.filter((_, fileIndex) => fileIndex !== index);
  }

  function openFilePicker() {
    fileInput?.click();
  }

  function handleDrop(event: DragEvent) {
    event.preventDefault();
    isDragging = false;
    addFiles(event.dataTransfer?.files ?? null);
  }

  async function analyseProfile() {
    validationErrors = [];
    errorMessage = '';
    scorecard = null;
    sources = [];
    requestId = '';

    if (!consent) {
      validationErrors = ['Consent is required before analysis.'];
      return;
    }
    if (!files.length && !resumeText.trim() && !portfolioUrl.trim() && !githubUrl.trim()) {
      validationErrors = ['Add resume text, a supported file, a portfolio note, or a GitHub profile URL.'];
      return;
    }

    const form = new FormData();
    for (const file of files) form.append('files', file, file.name);
    form.set('resume_text', resumeText);
    form.set('portfolio_url', portfolioUrl);
    form.set('github_url', githubUrl);
    form.set('consent', String(consent));

    try {
      status = files.length ? 'uploading' : 'analysing';
      const response = await postForm<ScreeningResponse>('/api/ai/screen', form);
      status = 'completed';
      scorecard = response.scorecard;
      sources = response.source_summaries;
      requestId = response.request_id;
    } catch (error) {
      status = 'error';
      if (error instanceof ApiRequestError) {
        requestId = error.requestId;
        errorMessage = error.message;
      } else {
        errorMessage = 'The profile could not be analysed. Please try again.';
      }
    }
  }
</script>

<svelte:head>
  <title>Smart Internship Ingestion | IMICRONS</title>
</svelte:head>

<section class="space-y-6">
  <div class="max-w-4xl">
    <p class="text-sm font-semibold uppercase tracking-[0.18em] text-[#D6B981]">Smart internship ingestion</p>
    <h2 class="mt-3 text-3xl font-black tracking-tight text-white sm:text-4xl">AI-assisted profile summary with evidence-first screening</h2>
    <p class="mt-3 max-w-3xl text-sm leading-6 text-[#A3A3A3]">
      Upload candidate material, add public GitHub context, and generate a validated scorecard for human review. Raw resume text is not written to client-side storage.
    </p>
  </div>

  <div class="rounded-md border border-[#D6B981]/25 bg-[#D6B981]/10 px-4 py-3 text-sm text-[#F5E6C8]">
    AI-assisted profile summary. Final internship decisions require human review.
  </div>

  <div class="grid gap-6 xl:grid-cols-[minmax(0,0.9fr)_minmax(0,1.1fr)]">
    <form class="space-y-4" onsubmit={(event) => event.preventDefault()}>
      <input
        bind:this={fileInput}
        class="sr-only"
        type="file"
        multiple
        accept={candidateAcceptAttribute}
        onchange={(event) => addFiles((event.currentTarget as HTMLInputElement).files)}
      />

      <button
        type="button"
        class="flex min-h-56 w-full flex-col items-center justify-center rounded-md border border-dashed px-6 py-8 text-center transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]
          {isDragging ? 'border-[#D6B981] bg-[#D6B981]/10' : 'border-white/15 bg-white/[0.035] hover:border-[#D6B981]/45 hover:bg-white/[0.055]'}"
        ondragenter={() => (isDragging = true)}
        ondragover={(event) => event.preventDefault()}
        ondragleave={() => (isDragging = false)}
        ondrop={handleDrop}
        onclick={openFilePicker}
      >
        <UploadCloud class="h-10 w-10 text-[#D6B981]" strokeWidth={1.5} />
        <span class="mt-4 text-base font-bold text-white">Drop resumes or select files</span>
        <span class="mt-2 max-w-md text-sm leading-6 text-[#A3A3A3]">PDF, DOCX, TXT, and JSON only. Maximum five files, 10 MB each.</span>
      </button>

      {#if files.length}
        <div class="space-y-2 rounded-md border border-white/10 bg-white/[0.035] p-4">
          <p class="text-xs font-bold uppercase tracking-[0.16em] text-[#A3A3A3]">Selected files</p>
          {#each files as file, index}
            <div class="flex items-center justify-between gap-3 rounded-md border border-white/10 bg-black/20 px-3 py-2">
              <div class="flex min-w-0 items-center gap-3">
                <FileText class="h-4 w-4 shrink-0 text-[#D6B981]" />
                <span class="truncate text-sm text-white">{file.name}</span>
                <span class="shrink-0 text-xs text-[#737373]">{(file.size / 1024 / 1024).toFixed(2)} MB</span>
              </div>
              <button
                type="button"
                class="rounded-md p-2 text-[#A3A3A3] transition hover:bg-white/10 hover:text-white focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]"
                aria-label={`Remove ${file.name}`}
                onclick={() => removeFile(index)}
              >
                <Trash2 size={16} />
              </button>
            </div>
          {/each}
        </div>
      {/if}

      <label class="block">
        <span class="text-sm font-semibold text-white">Resume text</span>
        <textarea
          bind:value={resumeText}
          class="mt-2 min-h-44 w-full rounded-md border border-white/10 bg-black/35 px-4 py-3 text-sm leading-6 text-white outline-none transition placeholder:text-[#737373] focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
          placeholder="Paste resume text or candidate-supplied profile notes..."
        ></textarea>
      </label>

      <div class="grid gap-4 sm:grid-cols-2">
        <label class="block">
          <span class="text-sm font-semibold text-white">Portfolio URL or note</span>
          <input
            bind:value={portfolioUrl}
            class="mt-2 h-11 w-full rounded-md border border-white/10 bg-black/35 px-3 text-sm text-white outline-none transition placeholder:text-[#737373] focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
            placeholder="https://portfolio.example"
          />
        </label>
        <label class="block">
          <span class="text-sm font-semibold text-white">GitHub profile URL</span>
          <input
            bind:value={githubUrl}
            class="mt-2 h-11 w-full rounded-md border border-white/10 bg-black/35 px-3 text-sm text-white outline-none transition placeholder:text-[#737373] focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
            placeholder="https://github.com/student"
          />
        </label>
      </div>

      <label class="flex items-start gap-3 rounded-md border border-white/10 bg-white/[0.035] p-4 text-sm leading-6 text-[#A3A3A3]">
        <input
          bind:checked={consent}
          type="checkbox"
          class="mt-1 h-4 w-4 rounded border-white/20 bg-black text-[#D6B981] focus:ring-[#D6B981]"
        />
        <span>
          The candidate consents to AI-assisted analysis for internship profile summarisation. AI may make mistakes, human review is required, and the candidate can request corrections.
        </span>
      </label>

      {#if validationErrors.length || errorMessage}
        <div class="rounded-md border border-red-400/25 bg-red-500/10 p-4 text-sm text-red-100" role="alert">
          <div class="flex items-start gap-3">
            <AlertTriangle class="mt-0.5 h-5 w-5 shrink-0 text-red-300" />
            <div>
              {#each validationErrors as message}
                <p>{message}</p>
              {/each}
              {#if errorMessage}
                <p>{errorMessage}</p>
              {/if}
              {#if requestId}
                <p class="mt-2 text-xs text-red-200/70">Request ID: {requestId}</p>
              {/if}
            </div>
          </div>
        </div>
      {/if}

      <button
        type="button"
        onclick={analyseProfile}
        disabled={status === 'uploading' || status === 'analysing'}
        class="inline-flex min-h-11 w-full items-center justify-center gap-2 rounded-md bg-[#D6B981] px-5 py-3 text-sm font-black text-black transition hover:bg-[#F5E6C8] focus:outline-none focus-visible:ring-2 focus-visible:ring-[#F5E6C8] disabled:cursor-not-allowed disabled:bg-white/10 disabled:text-[#737373]"
      >
        {#if status === 'uploading' || status === 'analysing'}
          <Loader2 class="h-4 w-4 animate-spin" />
          Analysing profile
        {:else}
          Analyse profile
        {/if}
      </button>
    </form>

    <div class="space-y-4">
      <div class="rounded-md border border-white/10 bg-white/[0.035] p-5">
        <div class="flex items-center gap-3">
          {#if status === 'completed'}
            <CheckCircle2 class="h-5 w-5 text-emerald-300" />
          {:else if status === 'error'}
            <AlertTriangle class="h-5 w-5 text-red-300" />
          {:else}
            <ShieldCheck class="h-5 w-5 text-[#D6B981]" />
          {/if}
          <div>
            <p class="text-sm font-bold text-white">Processing status</p>
            <p class="text-sm text-[#A3A3A3]">{statusCopy[status]}</p>
          </div>
        </div>
      </div>

      {#if status === 'uploading' || status === 'analysing'}
        <div class="space-y-3 rounded-md border border-white/10 bg-white/[0.035] p-5" aria-live="polite">
          <div class="h-4 w-2/3 animate-pulse rounded bg-white/10"></div>
          <div class="h-4 w-full animate-pulse rounded bg-white/10"></div>
          <div class="h-4 w-5/6 animate-pulse rounded bg-white/10"></div>
          <div class="h-28 animate-pulse rounded-md bg-white/10"></div>
        </div>
      {:else if scorecard}
        <article class="space-y-4 rounded-md border border-white/10 bg-white/[0.035] p-5">
          <div class="flex flex-col gap-4 border-b border-white/10 pb-5 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <p class="text-sm font-bold text-[#D6B981]">Technical fit</p>
              <p class="mt-1 text-5xl font-black text-white">{scorecard.technical_fit_score}</p>
              <p class="text-xs text-[#A3A3A3]">Confidence {(scorecard.confidence_score * 100).toFixed(0)}%</p>
            </div>
            <div class="rounded-md border border-[#D6B981]/20 bg-[#D6B981]/10 px-4 py-3 text-sm text-[#F5E6C8]">
              {scorecard.experience.estimated_level} level
              {#if scorecard.experience.estimated_years !== null}
                · {scorecard.experience.estimated_years} years estimated
              {/if}
            </div>
          </div>

          <div>
            <h3 class="text-lg font-bold text-white">Summary</h3>
            <p class="mt-2 text-sm leading-6 text-[#DADADA]">{scorecard.suitability_summary}</p>
          </div>

          <div class="grid gap-4 md:grid-cols-2">
            <section>
              <h3 class="text-sm font-bold uppercase tracking-[0.16em] text-[#A3A3A3]">Strengths</h3>
              <ul class="mt-3 space-y-2 text-sm text-[#DADADA]">
                {#each scorecard.strengths as item}
                  <li class="rounded-md bg-black/20 px-3 py-2">{item}</li>
                {/each}
              </ul>
            </section>
            <section>
              <h3 class="text-sm font-bold uppercase tracking-[0.16em] text-[#A3A3A3]">Development areas</h3>
              <ul class="mt-3 space-y-2 text-sm text-[#DADADA]">
                {#each scorecard.development_areas as item}
                  <li class="rounded-md bg-black/20 px-3 py-2">{item}</li>
                {/each}
              </ul>
            </section>
          </div>

          <section>
            <h3 class="text-sm font-bold uppercase tracking-[0.16em] text-[#A3A3A3]">Detected skills</h3>
            <div class="mt-3 flex flex-wrap gap-2">
              {#each [...scorecard.detected_skills.languages, ...scorecard.detected_skills.frameworks, ...scorecard.detected_skills.tools, ...scorecard.detected_skills.databases, ...scorecard.detected_skills.cloud_platforms, ...scorecard.detected_skills.domains] as skill}
                <span class="rounded-md border border-white/10 bg-black/25 px-2.5 py-1 text-xs font-semibold text-[#F5E6C8]">{skill}</span>
              {/each}
            </div>
          </section>

          <section>
            <h3 class="text-sm font-bold uppercase tracking-[0.16em] text-[#A3A3A3]">Evidence</h3>
            <div class="mt-3 space-y-3">
              {#each scorecard.evidence as item}
                <div class="rounded-md border border-white/10 bg-black/20 p-3">
                  <p class="text-sm font-semibold text-white">{item.supported_claim}</p>
                  <p class="mt-1 text-sm text-[#A3A3A3]">{item.short_evidence}</p>
                  <p class="mt-2 text-xs text-[#737373]">{item.source_id} · confidence {(item.confidence * 100).toFixed(0)}%</p>
                </div>
              {/each}
            </div>
          </section>

          <section class="grid gap-4 md:grid-cols-2">
            <label>
              <span class="text-sm font-semibold text-white">Candidate correction note</span>
              <textarea
                bind:value={correctionNote}
                class="mt-2 min-h-24 w-full rounded-md border border-white/10 bg-black/35 px-3 py-2 text-sm text-white outline-none focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
                placeholder="Record candidate correction request..."
              ></textarea>
            </label>
            <div class="space-y-3">
              <label class="block">
                <span class="text-sm font-semibold text-white">Reviewer override</span>
                <select
                  bind:value={reviewerDecision}
                  class="mt-2 h-11 w-full rounded-md border border-white/10 bg-black/35 px-3 text-sm text-white outline-none focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
                >
                  <option value="pending">Pending review</option>
                  <option value="needs_more_info">Needs more information</option>
                  <option value="approved_for_review">Move to human interview review</option>
                  <option value="not_a_fit">Not a fit after human review</option>
                </select>
              </label>
              <label class="block">
                <span class="text-sm font-semibold text-white">Reviewer notes</span>
                <textarea
                  bind:value={reviewerNotes}
                  class="mt-2 min-h-20 w-full rounded-md border border-white/10 bg-black/35 px-3 py-2 text-sm text-white outline-none focus:border-[#D6B981]/60 focus:ring-2 focus:ring-[#D6B981]/30"
                  placeholder="Visible only to reviewers in this session."
                ></textarea>
              </label>
            </div>
          </section>

          <footer class="border-t border-white/10 pt-4 text-xs leading-5 text-[#737373]">
            Generated {new Date(scorecard.generated_at).toLocaleString()} · Schema {scorecard.schema_version} · Request {requestId}
          </footer>
        </article>
      {:else}
        <div class="flex min-h-96 items-center justify-center rounded-md border border-dashed border-white/15 bg-white/[0.02] p-8 text-center">
          <div>
            <FileText class="mx-auto h-10 w-10 text-[#D6B981]" strokeWidth={1.5} />
            <p class="mt-4 text-base font-bold text-white">No analysis yet</p>
            <p class="mt-2 max-w-md text-sm leading-6 text-[#A3A3A3]">The validated scorecard, evidence list, audit details, and human review controls will appear here.</p>
          </div>
        </div>
      {/if}

      {#if sources.length}
        <div class="rounded-md border border-white/10 bg-white/[0.035] p-4">
          <h3 class="text-sm font-bold text-white">Analysed sources</h3>
          <div class="mt-3 space-y-2">
            {#each sources as source}
              <div class="flex items-center justify-between gap-3 rounded-md bg-black/20 px-3 py-2 text-xs">
                <span class="truncate text-[#DADADA]">{source.label}</span>
                <span class="shrink-0 text-[#737373]">{source.source_type}</span>
              </div>
            {/each}
          </div>
        </div>
      {/if}
    </div>
  </div>
</section>
