<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import Check from '@lucide/svelte/icons/check';

  const reasons = [
    { title: "First impressions happen in seconds", desc: "Your site is your digital storefront. Within 3 seconds, users decide to trust or leave." },
    { title: "Premium design builds trust", desc: "A clean, polished layout establishes credibility and positions you as an industry authority." },
    { title: "Clear layout increases enquiries", desc: "Strategic UX maps conversion funnels that naturally guide visitors toward contact forms." },
    { title: "Mobile-first design reaches everyone", desc: "Optimized configurations ensure pixel-perfect experiences across all device screens." },
    { title: "Fast websites keep visitors engaged", desc: "Speed optimization cuts bounce rates and ensures seamless navigation loops." },
    { title: "Strong branding is memorable", desc: "Cohesive visual systems trigger 3x better recall among potential clients." }
  ];

  const stats = [
    { num: "95%", label: "First impressions are design-driven" },
    { num: "3x", label: "Better brand recall with visual identity" },
    { num: "100%", label: "Responsive, mobile-first layouts" },
    { num: "99+", label: "Vite performance optimization speed" }
  ];

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      const tl = gsap.timeline({
        scrollTrigger: {
          trigger: '#why-vinsite',
          start: 'top 80%',
          toggleActions: 'play none none none'
        }
      });

      tl.fromTo('.why-visual', 
        { opacity: 0, scale: 0.97, x: -20 },
        { opacity: 1, scale: 1, x: 0, duration: 0.9, ease: 'power2.out' }
      )
      .fromTo('.why-content', 
        { opacity: 0, y: 25 },
        { opacity: 1, y: 0, duration: 0.8, ease: 'power3.out' },
        '-=0.8'
      )
      .fromTo('.why-reason-item', 
        { opacity: 0, x: 15 },
        { opacity: 1, x: 0, duration: 0.4, stagger: 0.08, ease: 'power2.out' },
        '-=0.5'
      )
      .fromTo('.why-stat-card', 
        { opacity: 0, y: 15 },
        { opacity: 1, y: 0, duration: 0.6, stagger: 0.08, ease: 'power3.out' },
        '-=0.4'
      );
    }
  });
</script>

<section 
  id="why-vinsite" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#050505] overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-16 lg:gap-12 items-center">
    
    <!-- Left Column: Design Dashboard Visual Card -->
    <div class="why-visual opacity-0 lg:col-span-6 w-full flex justify-center">
      <div class="w-full max-w-[480px] aspect-[0.9] rounded overflow-hidden bg-[#0D0D0D] border border-white/10 p-6 relative flex flex-col justify-between shadow-2xl">
        
        <!-- Grid Pattern Overlay -->
        <div class="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.01)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.01)_1px,transparent_1px)] bg-[size:32px_32px] pointer-events-none opacity-20"></div>
        
        <!-- Header -->
        <div class="relative z-10 flex items-center justify-between pb-3.5 border-b border-white/5 leading-none">
          <div class="flex items-center space-x-2">
            <span class="w-2 h-2 rounded-full bg-[#27c93f]"></span>
            <span class="text-[8px] font-mono text-[#737373] uppercase tracking-widest">PERFORMANCE_MONITOR</span>
          </div>
          <span class="text-[8px] font-mono text-[#D6B981] font-bold">100% ONLINE</span>
        </div>

        <!-- Center Interactive Elements -->
        <div class="relative z-10 flex-1 py-6 flex flex-col justify-center space-y-5">
          
          <!-- Layout wireframe visualization -->
          <div class="relative w-full h-24 bg-[#050505] rounded border border-white/5 p-4 flex flex-col justify-between">
            <div class="flex justify-between items-center leading-none">
              <div class="w-14 h-1.5 rounded-sm bg-white/10"></div>
              <div class="flex space-x-1">
                <span class="w-3.5 h-1.5 rounded bg-[#D6B981]/25 border border-[#D6B981]/30"></span>
                <span class="w-3.5 h-1.5 rounded bg-white/5"></span>
              </div>
            </div>
            <div class="flex-grow flex items-center justify-center">
              <svg class="w-full h-8 text-white/5" viewBox="0 0 100 20" fill="none" stroke="currentColor" stroke-width="1.2">
                <path d="M 0,12 L 20,8 L 40,14 L 60,6 L 80,16 L 100,6" stroke-linecap="round" stroke-linejoin="round"/>
                <circle cx="20" cy="8" r="1" fill="#D6B981"/>
                <circle cx="60" cy="6" r="1.5" fill="#D6B981"/>
              </svg>
            </div>
            <div class="flex justify-between text-[6px] font-mono text-[#737373] leading-none">
              <span>PING: 14ms</span>
              <span>LCP: 0.8s</span>
            </div>
          </div>

          <!-- Mini Speed/Core Card -->
          <div class="grid grid-cols-2 gap-4">
            <div class="rounded bg-white/[0.02] border border-white/5 p-3 flex items-center justify-between">
              <div class="space-y-0.5 text-left leading-none">
                <span class="text-[7px] font-mono text-[#737373] uppercase">Load Speed</span>
                <h5 class="text-sm font-bold text-[#F5F5F0] font-mono mt-1">0.4s</h5>
              </div>
              <div class="w-7 h-7 rounded-full border border-[#D6B981]/20 bg-[#D6B981]/5 flex items-center justify-center text-[#D6B981] text-[10px] font-mono font-bold">
                A+
              </div>
            </div>
            <div class="rounded bg-white/[0.02] border border-white/5 p-3 flex items-center justify-between">
              <div class="space-y-0.5 text-left leading-none">
                <span class="text-[7px] font-mono text-[#737373] uppercase">Core Vitals</span>
                <h5 class="text-sm font-bold text-[#27c93f] font-mono mt-1">PASS</h5>
              </div>
              <div class="w-3.5 h-3.5 text-[#D6B981]">⚡</div>
            </div>
          </div>

        </div>

        <!-- Telemetry log -->
        <div class="relative z-10 p-3 bg-white/[0.01] border border-white/5 rounded font-mono text-[8px] text-[#737373] text-left space-y-1 mt-auto leading-normal">
          <p class="text-slate-600">&gt; vite build --optimize</p>
          <p class="text-[#27c93f]">✔ Lighthouse performance metrics passed [LCP: 0.8s]</p>
          <p class="text-[#D6B981]">✔ Viewport responsive verification complete [100% OK]</p>
        </div>

      </div>
    </div>

    <!-- Right Column: Narrative & Stats Grid -->
    <div class="lg:col-span-6 flex flex-col justify-center space-y-8 text-left">
      
      <!-- Copy -->
      <div class="why-content opacity-0 space-y-4">
        <span class="text-xs font-bold uppercase tracking-[0.3em] text-[#D6B981] font-display">DESIGN VALUE</span>
        <h2 class="text-3xl md:text-5xl font-bold font-display uppercase text-[#F5F5F0] tracking-wide leading-tight">
          A website should not<br />just look good.
        </h2>
        <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed">
          It should build trust, command attention, and drive action. We focus on premium design aesthetics, fast load times, and custom layouts that differentiate your business.
        </p>
      </div>

      <!-- Point Checklist -->
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
        {#each reasons as reason}
          <div class="why-reason-item opacity-0 flex items-start space-x-2.5">
            <div class="w-4.5 h-4.5 rounded-full bg-[#D6B981]/10 border border-[#D6B981]/25 flex items-center justify-center text-[#D6B981] shrink-0 mt-0.5">
              <Check class="w-2.5 h-2.5" />
            </div>
            <div class="space-y-0.5">
              <h4 class="text-xs font-bold text-[#F5F5F0] uppercase tracking-wide font-display">{reason.title}</h4>
              <p class="text-[10px] text-[#737373] font-light leading-relaxed">{reason.desc}</p>
            </div>
          </div>
        {/each}
      </div>

      <!-- Compact 4-Grid Stats -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 border-t border-white/10 pt-8">
        {#each stats as stat}
          <div class="why-stat-card opacity-0 text-left space-y-1.5">
            <h4 class="text-2xl font-bold font-display text-[#D6B981] tracking-tight">{stat.num}</h4>
            <p class="text-[9px] font-mono text-[#737373] uppercase tracking-widest leading-normal">{stat.label}</p>
          </div>
        {/each}
      </div>

    </div>

  </div>
</section>
