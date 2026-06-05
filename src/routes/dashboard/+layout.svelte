<script lang="ts">
  import { page } from '$app/stores';
  import { BrainCircuit, ClipboardCheck, Code2, LayoutTemplate, ShieldCheck } from '@lucide/svelte';
  let { children } = $props();

  const navLinks = [
    { href: '/dashboard/register', name: 'Smart Ingestion', icon: ClipboardCheck },
    { href: '/dashboard/assessment', name: 'Coding Assessment', icon: Code2 },
    { href: '/dashboard/design-lab', name: 'Design Lab', icon: LayoutTemplate }
  ];
</script>

<div class="min-h-screen bg-[#050505] text-[#F5F5F0] font-sans selection:bg-[#D6B981]/25 selection:text-[#F5E6C8]">
  <div class="mx-auto flex min-h-screen w-full max-w-[1600px] flex-col lg:flex-row">
    <aside class="z-20 border-b border-white/10 bg-black/45 px-4 py-4 backdrop-blur-xl lg:sticky lg:top-0 lg:h-screen lg:w-72 lg:border-b-0 lg:border-r lg:px-6 lg:py-6">
      <div class="flex items-center justify-between gap-4 lg:flex-col lg:items-stretch lg:justify-start lg:gap-8">
        <a href="/" class="flex items-center gap-3 rounded-md focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981]">
          <div class="flex h-10 w-10 items-center justify-center rounded-md border border-[#D6B981]/30 bg-[#D6B981]/12 font-bold tracking-wider text-[#F5E6C8] shadow-lg shadow-black/30">iM</div>
          <div>
            <h1 class="text-lg font-extrabold tracking-tight text-white">imicrons</h1>
            <p class="text-xs font-medium text-[#A3A3A3]">AI dashboard</p>
          </div>
        </a>

        <nav class="flex gap-2 overflow-x-auto lg:flex-col lg:overflow-visible" aria-label="Dashboard">
          {#each navLinks as link}
            {@const Icon = link.icon}
            <a
              href={link.href}
              class="flex min-h-11 shrink-0 items-center gap-3 rounded-md border px-3 py-2 text-sm font-semibold transition focus:outline-none focus-visible:ring-2 focus-visible:ring-[#D6B981] lg:px-4
              {$page.url.pathname === link.href
                ? 'border-[#D6B981]/40 bg-[#D6B981]/12 text-[#F5E6C8]'
                : 'border-transparent text-[#A3A3A3] hover:border-white/10 hover:bg-white/[0.04] hover:text-white'}"
            >
              <Icon size={18} strokeWidth={1.9} />
              <span>{link.name}</span>
            </a>
          {/each}
        </nav>
      </div>

      <div class="mt-6 hidden rounded-md border border-white/10 bg-white/[0.035] p-4 lg:block">
        <div class="flex items-start gap-3">
          <ShieldCheck class="mt-0.5 h-5 w-5 text-[#D6B981]" strokeWidth={1.8} />
          <div>
            <p class="text-sm font-bold text-white">Human review required</p>
            <p class="mt-1 text-xs leading-5 text-[#A3A3A3]">AI output supports reviewers. It never makes final internship decisions.</p>
          </div>
        </div>
      </div>
    </aside>

    <main class="min-w-0 flex-1 px-4 py-5 sm:px-6 lg:px-8 lg:py-8">
      <div class="mb-6 flex items-center gap-3 rounded-md border border-white/10 bg-white/[0.035] px-4 py-3 text-sm text-[#A3A3A3] backdrop-blur-xl">
        <BrainCircuit size={18} class="text-[#D6B981]" strokeWidth={1.8} />
        <div>
          <p class="font-semibold text-[#F5F5F0]">NVIDIA Nemotron AI workspace</p>
          <p class="text-xs">Private keys stay server-side. Reasoning traces are discarded before any response reaches the browser.</p>
        </div>
      </div>
      {@render children()}
    </main>
  </div>
</div>
