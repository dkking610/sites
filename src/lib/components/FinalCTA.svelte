<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import ArrowRight from '@lucide/svelte/icons/arrow-right';

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: '#final-cta',
          start: 'top 80%',
          toggleActions: 'play none none none'
        }
      });

      tl.fromTo('.final-cta-bg', 
        { scale: 1.02, opacity: 0 },
        { opacity: 1, scale: 1, duration: 1.0, ease: 'power2.out' }
      )
      .fromTo('.final-cta-text', 
        { opacity: 0, y: 20 },
        { opacity: 1, y: 0, duration: 0.8, ease: 'power3.out' },
        '-=0.8'
      )
      .fromTo('.final-cta-btn', 
        { opacity: 0, y: 10 },
        { opacity: 1, y: 0, duration: 0.6, ease: 'power3.out', stagger: 0.12 },
        '-=0.5'
      );
    }
  });
</script>

<section 
  id="final-cta" 
  class="relative w-full py-20 px-6 md:px-12 xl:px-24 bg-[#050505] overflow-hidden border-b border-white/10"
>
  <div class="w-full max-w-7xl mx-auto">
    
    <!-- Mega CTA Block -->
    <div class="relative w-full rounded overflow-hidden bg-[#0D0D0D] p-8 md:p-12 xl:p-16 border border-white/10 flex flex-col lg:flex-row items-center justify-between gap-8 min-h-[320px] shadow-2xl">
      
      <!-- Faint spotlight background overlay (warm gold) -->
      <div class="final-cta-bg opacity-0 absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(214,185,129,0.06)_0%,transparent_70%)] pointer-events-none"></div>
      
      <!-- Faint grid pattern -->
      <div class="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.015)_1px,transparent_1px)] bg-[size:20px_20px] opacity-[0.1] pointer-events-none"></div>

      <!-- Text -->
      <div class="relative z-10 max-w-xl text-left space-y-4 final-cta-text opacity-0">
        <h2 class="text-3xl md:text-[40px] font-bold font-display uppercase tracking-wide text-[#F5F5F0] leading-tight">
          Ready to build a website<br />that grows your brand?
        </h2>
        <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed max-w-md">
          Let’s create a digital presence that looks premium, builds trust, and helps your business convert more visitors.
        </p>
      </div>

      <!-- Buttons -->
      <div class="relative z-10 flex flex-wrap items-center gap-4">
        <a 
          href="#contact" 
          class="final-cta-btn opacity-0 inline-flex items-center justify-center px-7 py-3.5 rounded text-xs font-bold uppercase tracking-[0.2em] text-[#050505] bg-[#D6B981] hover:bg-[#C9A96A] transition-all duration-300 transform hover:-translate-y-0.5"
        >
          Start a Project
          <ArrowRight class="w-4 h-4 ml-2" />
        </a>
        <a 
          href="https://linkedin.com" 
          target="_blank" 
          rel="noopener noreferrer"
          class="final-cta-btn opacity-0 inline-flex items-center justify-center px-7 py-3.5 rounded text-xs font-bold uppercase tracking-[0.2em] text-[#F5F5F0] border border-white/10 hover:border-white/20 hover:bg-white/5 transition-all duration-300 transform hover:-translate-y-0.5"
        >
          Message on LinkedIn
        </a>
      </div>

    </div>

  </div>
</section>
