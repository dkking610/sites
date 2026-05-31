<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import Check from '@lucide/svelte/icons/check';

  const packages = [
    {
      name: "Starter Website",
      price: "$299",
      desc: "For personal brands, creators, portfolios, and single service pages.",
      features: [
        "1–3 pages custom design",
        "100% responsive layouts",
        "Basic GSAP animations",
        "Contact section & form integration",
        "1 round of revisions",
        "Domain setup & delivery support"
      ],
      cta: "Get Started",
      popular: false,
      glow: "border-white/10 bg-[#080808]",
      btnClass: "border border-white/10 hover:border-white/20 hover:bg-white/5 text-[#F5F5F0]"
    },
    {
      name: "Business Website",
      price: "$699",
      desc: "Best for growing businesses that need a high-trust online presence to generate leads.",
      features: [
        "5–8 pages premium layout",
        "Custom UI/UX brand styling",
        "Lead capture & service funnels",
        "SEO-optimized content structure",
        "Interactive hover micro-animations",
        "3 rounds of revisions",
        "Speed & latency audits",
        "Priority deployment support"
      ],
      cta: "Choose Business",
      popular: true,
      glow: "border-[#D6B981] scale-102 z-10 bg-[#0D0D0D] shadow-[0_20px_50px_rgba(0,0,0,0.8)]",
      btnClass: "bg-[#D6B981] hover:bg-[#C9A96A] text-[#050505]"
    },
    {
      name: "Premium Website",
      price: "$1,499",
      desc: "For premium brands that want a high-end, fully custom digital experience.",
      features: [
        "Complete bespoke custom design",
        "Unlimited page creations",
        "Advanced interactive animations",
        "Subtle 3D visual integrations",
        "CMS (Sanity/Strapi) integration",
        "Conversion rate optimization audits",
        "Speed optimized (Vite/Svelte)",
        "1 month post-launch support"
      ],
      cta: "Go Premium",
      popular: false,
      glow: "border-white/10 bg-[#080808]",
      btnClass: "border border-white/10 hover:border-white/20 hover:bg-white/5 text-[#F5F5F0]"
    }
  ];

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      gsap.fromTo('.price-card', 
        { opacity: 0, y: 30 },
        { 
          opacity: 1, 
          y: 0, 
          duration: 0.8, 
          stagger: 0.1,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.pricing-grid',
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }
  });
</script>

<section 
  id="pricing" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#050505] overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title -->
    <div class="flex flex-col items-center text-center space-y-4 max-w-xl mx-auto">
      <span class="text-xs font-bold uppercase tracking-[0.3em] text-[#D6B981] font-display">PRICING PACKAGES</span>
      <h2 class="text-3xl md:text-5xl font-bold font-display uppercase tracking-wide text-[#F5F5F0]">
        SIMPLE PACKAGES
      </h2>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed">
        Transparent pricing designed for serious brands. No hidden developer fees or layout constraints.
      </p>
    </div>

    <!-- Pricing Grid -->
    <div class="pricing-grid grid grid-cols-1 md:grid-cols-3 gap-8 items-stretch max-w-5xl mx-auto w-full">
      {#each packages as pack}
        <div class="price-card opacity-0 group flex flex-col justify-between p-8 rounded border transition-all duration-300 relative {pack.glow}">
          
          {#if pack.popular}
            <!-- Popular Ribbon -->
            <span class="absolute top-4 right-6 bg-[#D6B981] text-[8px] font-mono font-bold tracking-widest text-[#050505] px-2.5 py-0.5 rounded uppercase border border-transparent">
              POPULAR
            </span>
          {/if}

          <!-- Header -->
          <div class="space-y-3.5 text-left">
            <h3 class="text-base font-bold font-display text-[#F5F5F0] uppercase tracking-wider">{pack.name}</h3>
            <p class="text-xs text-[#737373] font-light leading-relaxed min-h-[48px]">{pack.desc}</p>
            
            <div class="pt-2 flex items-baseline space-x-2 leading-none">
              <span class="text-3xl font-bold font-display text-[#F5F5F0]">{pack.price}</span>
              <span class="text-[9px] text-[#737373] font-mono">/ PROJECT</span>
            </div>
          </div>

          <!-- Feature List -->
          <ul class="my-8 space-y-3 text-left border-t border-white/10 pt-8 flex-1">
            {#each pack.features as feat}
              <li class="flex items-start space-x-3 text-xs text-[#A3A3A3] font-light">
                <div class="w-4 h-4 rounded-full bg-[#D6B981]/10 border border-[#D6B981]/25 flex items-center justify-center text-[#D6B981] shrink-0 mt-0.5">
                  <Check class="w-2.5 h-2.5" />
                </div>
                <span>{feat}</span>
              </li>
            {/each}
          </ul>

          <!-- CTA Button -->
          <a 
            href="#contact" 
            class="w-full inline-flex items-center justify-center py-3.5 rounded text-xs font-bold uppercase tracking-[0.2em] transition-all duration-300 transform hover:-translate-y-0.5 {pack.btnClass}"
          >
            {pack.cta}
          </a>

        </div>
      {/each}
    </div>

    <!-- Review Booking CTA Link -->
    <div class="flex flex-col items-center pt-8 space-y-2 leading-none">
      <p class="text-xs text-[#737373] font-light">Not sure which package fits your business goals?</p>
      <a 
        href="#contact" 
        class="text-xs font-bold uppercase tracking-[0.25em] text-[#F5F5F0] hover:text-[#D6B981] transition-colors duration-300 border-b border-white/20 hover:border-[#D6B981]/50 pb-1 font-display"
      >
        Book a Free Website Review
      </a>
    </div>

  </div>
</section>
