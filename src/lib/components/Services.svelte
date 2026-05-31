<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import ArrowRight from '@lucide/svelte/icons/arrow-right';

  const services = [
    {
      num: "01",
      title: "Custom Website Design",
      desc: "Modern, responsive, brand-focused website interfaces designed to impress visitors, build instant credibility, and convert traffic.",
      icon: `<svg class="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
               <rect x="2" y="3" width="20" height="14" rx="2" stroke-linecap="round" stroke-linejoin="round"/>
               <line x1="2" y1="7" x2="22" y2="7" stroke-linecap="round"/>
               <circle cx="6" cy="19" r="1"/>
               <path d="M14 11l-3 3l-2-2" stroke-linecap="round" stroke-linejoin="round"/>
             </svg>`
    },
    {
      num: "02",
      title: "Landing Pages",
      desc: "High-converting single-page landing structures optimized for product launches, ad campaigns, social leads, and checkouts.",
      icon: `<svg class="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
               <circle cx="12" cy="12" r="9" stroke-linecap="round" stroke-linejoin="round"/>
               <line x1="12" y1="2" x2="12" y2="22" stroke-linecap="round"/>
               <line x1="2" y1="12" x2="22" y2="12" stroke-linecap="round"/>
             </svg>`
    },
    {
      num: "03",
      title: "Business Websites",
      desc: "Professional websites tailored for corporate service providers, consulting agencies, local establishments, and startup brands.",
      icon: `<svg class="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
               <path d="M3 21h18M5 21V5a2 2 0 012-2h10a2 2 0 012 2v16" stroke-linecap="round" stroke-linejoin="round"/>
               <rect x="8" y="6" width="3" height="3" rx="0.5"/>
               <rect x="13" y="6" width="3" height="3" rx="0.5"/>
             </svg>`
    },
    {
      num: "04",
      title: "Portfolio Websites",
      desc: "Stunning personal and creative portfolios featuring visual galleries, subtle animations, and layouts that make your case studies pop.",
      icon: `<svg class="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
               <rect x="3" y="3" width="18" height="18" rx="2" stroke-linecap="round" stroke-linejoin="round"/>
               <path d="M3 14l4-4a2 2 0 012.828 0L14 14m-1-1l1.5-1.5a2 2 0 012.828 0L21 15" stroke-linecap="round"/>
             </svg>`
    },
    {
      num: "05",
      title: "UI/UX Design",
      desc: "Clean user flows, interactive wireframes, polished styling patterns, and intuitive system architectures focused on user engagement.",
      icon: `<svg class="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
               <circle cx="7" cy="7" r="4" stroke-linecap="round" stroke-linejoin="round"/>
               <circle cx="17" cy="17" r="4" stroke-linecap="round" stroke-linejoin="round"/>
               <path d="M7 11v4a2 2 0 002 2h4" stroke-linecap="round" stroke-linejoin="round"/>
             </svg>`
    },
    {
      num: "06",
      title: "Website Redesign",
      desc: "Upgrading legacy, slow, or outdated web layouts into modern, lightning-fast, and mobile-friendly digital experiences.",
      icon: `<svg class="w-8 h-8" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
               <path d="M4 4v5h.582m15.356 2A8.001 8.001 0 1121.2 8H17" stroke-linecap="round" stroke-linejoin="round"/>
               <polyline points="15 5 19 9 15 13" stroke-linecap="round" stroke-linejoin="round"/>
             </svg>`
    }
  ];

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      gsap.fromTo('.service-card', 
        { opacity: 0, y: 20 },
        { 
          opacity: 1, 
          y: 0, 
          duration: 0.6, 
          stagger: 0.08,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.services-grid',
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }
  });
</script>

<section 
  id="services" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#050505]"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title Section -->
    <div class="flex flex-col items-center text-center max-w-2xl mx-auto space-y-3.5">
      <span class="text-[10px] font-bold uppercase tracking-[0.25em] text-[#D6B981] font-display">CAPABILITIES</span>
      <h2 class="text-3xl md:text-5xl font-bold font-display uppercase text-[#F5F5F0] tracking-wide">
        OUR SERVICES
      </h2>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed max-w-md">
        Everything your website needs to look premium, build trust, and perform better.
      </p>
    </div>

    <!-- 6-Block Grid -->
    <div class="services-grid grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      {#each services as service}
        <div class="service-card opacity-0 group relative p-8 rounded bg-[#0D0D0D] border border-white/10 hover:border-[#D6B981]/50 transition-all duration-300 hover:-translate-y-1">
          
          <!-- Card Header (Icon & Num) -->
          <div class="flex items-center justify-between">
            <div class="p-2.5 bg-white/5 border border-white/10 rounded text-[#D6B981] group-hover:text-[#F5E6C8] transition-colors duration-300">
              {@html service.icon}
            </div>
            <span class="font-mono text-[8px] text-[#737373] tracking-wider">{service.num} // STUDIO_SPEC</span>
          </div>

          <!-- Description -->
          <div class="space-y-3 text-left pt-6">
            <h3 class="text-base font-bold font-display text-[#F5F5F0] transition-colors duration-300 uppercase tracking-wide">
              {service.title}
            </h3>
            <p class="text-xs text-[#A3A3A3] font-light leading-relaxed">
              {service.desc}
            </p>
          </div>

          <!-- Text Link CTA -->
          <div class="pt-6">
            <a 
              href="#contact" 
              class="inline-flex items-center text-[10px] font-bold uppercase tracking-[0.2em] text-[#A3A3A3] group-hover:text-[#D6B981] transition-colors duration-300"
            >
              <span>Discuss Project</span>
              <ArrowRight class="w-3.5 h-3.5 ml-1.5 group-hover:translate-x-1 transition-transform" />
            </a>
          </div>
        </div>
      {/each}
    </div>

  </div>
</section>
