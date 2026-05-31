<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import HeroVisual from './HeroVisual.svelte';
  import ArrowRight from '@lucide/svelte/icons/arrow-right';

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      
      const tl = gsap.timeline({ defaults: { ease: 'power3.out' } });
      
      tl.fromTo('.hero-subtitle', 
        { opacity: 0, y: 12 }, 
        { opacity: 1, y: 0, duration: 0.8, delay: 0.2 }
      );
      
      tl.fromTo('.hero-title-line', 
        { opacity: 0, y: 20 }, 
        { opacity: 1, y: 0, duration: 0.85, stagger: 0.12 },
        '-=0.6'
      );
      
      tl.fromTo('.hero-desc', 
        { opacity: 0, y: 15 }, 
        { opacity: 1, y: 0, duration: 0.8 },
        '-=0.6'
      );
      
      tl.fromTo('.hero-btns', 
        { opacity: 0, y: 10 }, 
        { opacity: 1, y: 0, duration: 0.8 },
        '-=0.6'
      );

      tl.fromTo('.hero-trust-line',
        { opacity: 0 },
        { opacity: 1, duration: 0.8 },
        '-=0.4'
      );
    }
  });
</script>

<section 
  id="home" 
  class="relative w-full min-h-screen pt-36 md:pt-40 pb-16 px-6 md:px-12 xl:px-24 flex items-center justify-center border-b border-white/10"
>
  
  <div class="w-full max-w-7xl grid grid-cols-1 lg:grid-cols-12 gap-16 lg:gap-8 items-center">
    
    <!-- Left Column (Copy) -->
    <div class="lg:col-span-6 flex flex-col justify-center space-y-6 md:space-y-7 z-10 text-left">
      
      <!-- Subtitle -->
      <div class="hero-subtitle opacity-0 flex items-center space-x-2">
        <span class="w-1.5 h-1.5 rounded-full bg-[#D6B981]"></span>
        <span class="text-[10px] font-bold tracking-[0.25em] text-[#D6B981] uppercase font-display">
          PREMIUM WEB DESIGN STUDIO
        </span>
      </div>

      <!-- Main Headline -->
      <h1 class="font-display font-bold text-4xl sm:text-5xl md:text-[54px] tracking-tight leading-[1.1] text-[#F5F5F0]">
        <span class="hero-title-line block opacity-0">Design-led websites</span>
        <span class="hero-title-line block opacity-0">for brands that want</span>
        <span class="hero-title-line block text-[#D6B981] opacity-0">to be taken seriously.</span>
      </h1>

      <!-- Value Proposition -->
      <p class="hero-desc opacity-0 text-sm md:text-base text-[#A3A3A3] max-w-lg leading-relaxed font-light">
        VinSite creates clean, fast, and conversion-focused websites for businesses, creators, and startups that need a stronger digital presence.
      </p>

      <!-- Action Buttons -->
      <div class="hero-btns opacity-0 flex flex-wrap items-center gap-4 pt-2">
        <a 
          href="#contact" 
          class="group inline-flex items-center justify-center px-7 py-3.5 rounded text-xs font-bold uppercase tracking-[0.2em] text-[#050505] bg-[#D6B981] hover:bg-[#C9A96A] transition-all duration-300 transform hover:-translate-y-0.5"
        >
          Start a Project
          <ArrowRight class="w-4 h-4 ml-2 group-hover:translate-x-1.5 transition-transform duration-300" />
        </a>
        <a 
          href="#work" 
          class="inline-flex items-center justify-center px-7 py-3.5 rounded text-xs font-bold uppercase tracking-[0.2em] text-[#F5F5F0] border border-white/10 hover:border-white/20 hover:bg-white/5 transition-all duration-300 transform hover:-translate-y-0.5"
        >
          View Our Work
        </a>
      </div>

      <!-- Trust Line -->
      <div class="hero-trust-line opacity-0 pt-4 flex items-center">
        <span class="text-[10px] uppercase font-mono tracking-widest text-[#737373]">
          Built for founders, service businesses, creators, and growing brands.
        </span>
      </div>

    </div>

    <!-- Right Column (Showcase Visual) -->
    <div class="lg:col-span-6 w-full flex items-center justify-center relative">
      <HeroVisual />
    </div>

  </div>
</section>
