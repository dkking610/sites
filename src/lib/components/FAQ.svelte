<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import ChevronDown from '@lucide/svelte/icons/chevron-down';

  const faqs = [
    {
      q: "How long does a website take?",
      a: "Most custom websites take 1–3 weeks depending on complexity, page count, integrations, and speed of content collection."
    },
    {
      q: "Can you redesign my old website?",
      a: "Yes, VinSite specializes in modernizing outdated layouts. We overhaul visual designs, performance speeds, responsiveness, and overall user flow experiences."
    },
    {
      q: "Will the website work on mobile?",
      a: "Absolutely. Every project we engineer is built mobile-first. We rigorously audit rendering layouts across iOS, Android, and tablets to prevent content overflows."
    },
    {
      q: "Can I use this for my business?",
      a: "Yes. We design and build systems tailored for local service providers, startups, consulting agencies, creative portfolios, education academies, clinics, restaurants, and SaaS companies."
    },
    {
      q: "Do you include animations?",
      a: "Yes. We integrate smooth, premium animations (such as GSAP triggers and Lenis scroll effects) strategically when they elevate user engagement and explain content clearly."
    },
    {
      q: "Can this be posted as a LinkedIn portfolio project?",
      a: "Yes. The codebase is engineered to senior creative designer standards, making it highly polished for portfolio displays and attracting premium clients."
    }
  ];

  let openIndex = $state(null);

  function toggleFAQ(idx) {
    openIndex = openIndex === idx ? null : idx;
  }

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      gsap.fromTo('.faq-item', 
        { opacity: 0, y: 15 },
        { 
          opacity: 1, 
          y: 0, 
          duration: 0.6, 
          stagger: 0.08,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.faq-list',
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }
  });
</script>

<section 
  id="faq" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#0D0D0D] overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title -->
    <div class="flex flex-col items-center text-center space-y-4 max-w-xl mx-auto">
      <span class="text-xs font-bold uppercase tracking-[0.3em] text-[#D6B981] font-display">QUESTIONS</span>
      <h2 class="text-3xl md:text-5xl font-bold font-display uppercase tracking-wide text-[#F5F5F0]">
        COMMON FAQS
      </h2>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed">
        Frequently asked questions about our process, timelines, packages, and technical capabilities.
      </p>
    </div>

    <!-- Accordion List (Minimal Border-Bottom Style) -->
    <div class="faq-list flex flex-col max-w-3xl mx-auto w-full relative z-10 text-left">
      {#each faqs as faq, idx}
        <div class="faq-item opacity-0 border-b border-white/10 overflow-hidden py-1">
          
          <!-- Question Toggle Header -->
          <button 
            class="w-full py-4.5 flex items-center justify-between text-left focus:outline-none group cursor-pointer"
            onclick={() => toggleFAQ(idx)}
            aria-expanded={openIndex === idx}
          >
            <span class="text-sm font-bold text-[#F5F5F0] group-hover:text-[#D6B981] transition-colors duration-300 font-display">{faq.q}</span>
            <ChevronDown class="w-4 h-4 text-[#737373] transform transition-transform duration-300 {openIndex === idx ? 'rotate-180 text-[#D6B981]' : ''}" />
          </button>

          <!-- Answer Body -->
          <div 
            class="transition-all duration-300 ease-in-out overflow-hidden"
            style="max-height: {openIndex === idx ? '160px' : '0px'};"
          >
            <div class="pb-5 text-xs text-[#A3A3A3] font-light leading-relaxed">
              {faq.a}
            </div>
          </div>

        </div>
      {/each}
    </div>

  </div>
</section>
