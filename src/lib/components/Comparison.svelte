<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import X from '@lucide/svelte/icons/x';
  import Check from '@lucide/svelte/icons/check';

  const templateFeatures = [
    "Generic design that blends into competitors",
    "Weak branding with minimal customization options",
    "Limited or bloated layout structures that lag",
    "Poor conversion flow causing lost potential leads",
    "Generic mobile styling with layout glitches",
    "Rigid pre-made sections that don't fit your content"
  ];

  const vinsiteFeatures = [
    "Custom premium design tailored for your brand",
    "Strong, memorable visual identity and theme",
    "Fully tailored layouts optimized for 60 FPS",
    "Conversion-focused design built to capture enquiries",
    "Seamless mobile-first responsive experience",
    "Unique structural grids built around your actual copy"
  ];

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      gsap.fromTo('.compare-card', 
        { opacity: 0, y: 25 },
        { 
          opacity: 1, 
          y: 0, 
          duration: 0.8, 
          stagger: 0.1,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.comparison-container',
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }
  });
</script>

<section 
  id="comparison" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#050505] overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title -->
    <div class="flex flex-col items-center text-center space-y-4 max-w-xl mx-auto">
      <span class="text-[10px] font-bold uppercase tracking-[0.25em] text-[#D6B981] font-display">SIDE-BY-SIDE</span>
      <h2 class="text-3xl md:text-5xl font-bold font-display uppercase tracking-wide text-[#F5F5F0] leading-tight">
        TEMPLATE VS VINSITE
      </h2>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed">
        Why buying a generic template could be costing your business more than you think.
      </p>
    </div>

    <!-- Comparison Grid (2 Columns) -->
    <div class="comparison-container grid grid-cols-1 md:grid-cols-2 gap-8 max-w-4xl mx-auto w-full items-stretch relative z-10">
      
      <!-- Template Website Card (Left) -->
      <div class="compare-card opacity-0 rounded bg-[#0D0D0D] border border-white/10 p-8 flex flex-col space-y-8 relative overflow-hidden">
        <div class="text-left leading-none">
          <span class="text-[8px] font-mono tracking-widest text-[#737373] uppercase">THE COMMON PATH</span>
          <h3 class="text-lg font-bold font-display text-[#F5F5F0] mt-2.5 uppercase">Template Website</h3>
          <p class="text-xs text-[#737373] font-light leading-relaxed mt-2">
            Generic themes that make your company look like everyone else, yielding low engagement rates.
          </p>
        </div>

        <ul class="space-y-4 flex-1 text-left">
          {#each templateFeatures as feat}
            <li class="flex items-start space-x-3 text-xs text-[#737373] font-light">
              <div class="w-4 h-4 rounded-full bg-red-500/10 border border-red-500/20 flex items-center justify-center text-red-500 shrink-0 mt-0.5">
                <X class="w-2.5 h-2.5" />
              </div>
              <span>{feat}</span>
            </li>
          {/each}
        </ul>

        <div class="h-6"></div>
      </div>

      <!-- VinSite Website Card (Right) -->
      <div class="compare-card opacity-0 rounded bg-[#080808] border border-[#D6B981] p-8 flex flex-col space-y-8 relative overflow-hidden shadow-[0_20px_50px_rgba(0,0,0,0.8)]">
        
        <div class="text-left leading-none">
          <span class="text-[8px] font-mono tracking-widest text-[#D6B981] uppercase font-bold">THE PREMIUM PATH</span>
          <h3 class="text-lg font-bold font-display text-[#F5F5F0] mt-2.5 uppercase">VinSite Custom Website</h3>
          <p class="text-xs text-[#A3A3A3] font-light leading-relaxed mt-2">
            Custom engineered digital experiences tailored around your brand guidelines to convert.
          </p>
        </div>

        <ul class="space-y-4 flex-1 text-left">
          {#each vinsiteFeatures as feat}
            <li class="flex items-start space-x-3 text-xs text-[#F5F5F0] font-medium">
              <div class="w-4 h-4 rounded-full bg-[#D6B981]/10 border border-[#D6B981]/25 flex items-center justify-center text-[#D6B981] shrink-0 mt-0.5">
                <Check class="w-2.5 h-2.5" />
              </div>
              <span>{feat}</span>
            </li>
          {/each}
        </ul>

        <div class="h-6 flex items-center justify-center leading-none">
          <span class="text-[9px] font-bold tracking-[0.25em] uppercase font-mono text-[#D6B981] bg-[#D6B981]/10 border border-[#D6B981]/20 px-3.5 py-1.5 rounded">
            BUILT FOR IMPACT
          </span>
        </div>
      </div>

    </div>

  </div>
</section>
