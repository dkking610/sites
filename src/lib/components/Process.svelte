<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import Compass from '@lucide/svelte/icons/compass';
  import TrendingUp from '@lucide/svelte/icons/trending-up';
  import Palette from '@lucide/svelte/icons/palette';
  import Code from '@lucide/svelte/icons/code';
  import Rocket from '@lucide/svelte/icons/rocket';

  const steps = [
    {
      num: "01",
      name: "Discover",
      icon: Compass,
      desc: "We understand your brand, goals, target audience, and website needs through deep research."
    },
    {
      num: "02",
      name: "Strategy",
      icon: TrendingUp,
      desc: "We plan the layout structure, page indexing, content flow, and conversion-funnel actions."
    },
    {
      num: "03",
      name: "Design",
      icon: Palette,
      desc: "We create a high-fidelity visual design that represents your unique brand identity."
    },
    {
      num: "04",
      name: "Build",
      icon: Code,
      desc: "We develop the website using clean, responsive, fast, and SEO-optimized code."
    },
    {
      num: "05",
      name: "Launch",
      icon: Rocket,
      desc: "We run quality audits, optimize core metrics, and deploy the website to the web."
    }
  ];

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      gsap.fromTo('.process-step', 
        { opacity: 0, scale: 0.95, y: 25 },
        { 
          opacity: 1, 
          scale: 1,
          y: 0,
          duration: 0.8, 
          stagger: 0.1,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.process-timeline',
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }
  });
</script>

<section 
  id="process" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#0D0D0D] overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title -->
    <div class="flex flex-col items-center text-center space-y-4 max-w-xl mx-auto">
      <span class="text-xs font-bold uppercase tracking-[0.3em] text-[#D6B981] font-display">OUR METHODOLOGY</span>
      <h2 class="text-3xl md:text-5xl font-bold font-display uppercase tracking-wide text-[#F5F5F0]">
        OUR PROCESS
      </h2>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed max-w-md">
        From idea to launch, without confusion. We follow a refined methodology to ensure complete alignment at every stage.
      </p>
    </div>

    <!-- Timeline Wrapper -->
    <div class="process-timeline relative w-full pt-8 pb-12">
      
      <!-- Desktop Dotted Connector Line -->
      <div class="hidden lg:block absolute top-[48px] left-[10%] right-[10%] h-[1px] border-t border-dashed border-white/10 pointer-events-none z-0"></div>

      <!-- Steps Grid -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-8 relative z-10">
        {#each steps as step, index}
          {@const Icon = step.icon}
          <div class="process-step opacity-0 group flex flex-col items-center text-center space-y-6">
            
            <!-- Step Node (Circle with Icon) -->
            <div class="relative flex items-center justify-center">
              <div class="w-16 h-16 rounded-full border border-white/10 bg-[#080808]/85 text-[#737373] flex items-center justify-center group-hover:scale-105 group-hover:border-[#D6B981] group-hover:text-[#D6B981] transition-all duration-300">
                <Icon class="w-5.5 h-5.5" />
              </div>
              
              <!-- Floating step index badge -->
              <span class="absolute -top-1 -right-1 font-mono text-[8px] bg-[#111111] border border-white/10 px-2 py-0.5 rounded text-[#D6B981] font-bold">
                {step.num}
              </span>
            </div>

            <!-- Title & Description -->
            <div class="space-y-2 max-w-[220px]">
              <h3 class="text-base font-bold font-display text-[#F5F5F0] transition-colors duration-300">
                {step.name}
              </h3>
              <p class="text-xs text-[#A3A3A3] leading-relaxed font-light">
                {step.desc}
              </p>
            </div>
            
            <!-- Mobile visual connecting arrow -->
            {#if index < 4}
              <span class="lg:hidden text-[#737373] font-bold text-lg py-1">↓</span>
            {/if}
          </div>
        {/each}
      </div>

    </div>

  </div>
</section>
