<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import ArrowUpRight from '@lucide/svelte/icons/arrow-up-right';

  const projects = [
    {
      name: "LuxeNest Interiors",
      category: "Interior Design Website",
      result: "+180% Enquiries",
      desc: "An elegant, high-end editorial website crafted for a luxury interior architecture studio.",
      style: "Luxury, Editorial, Minimalist",
      grad: "from-[#080808] to-[#111111]",
      mockup: `
        <div class="w-full h-full flex flex-col p-4 bg-[#050505] border border-white/10 rounded relative overflow-hidden text-left">
          <div class="flex items-center justify-between pb-2 border-b border-white/10">
            <span class="text-[7px] font-mono tracking-widest text-[#F5F5F0] font-bold uppercase">L_NEST</span>
            <span class="w-1.5 h-1.5 rounded-full bg-[#D6B981]"></span>
          </div>
          <div class="flex-1 flex flex-col justify-center space-y-2 pt-2">
            <span class="text-[5px] uppercase tracking-widest text-[#737373] font-mono">EDITORIAL SPACES</span>
            <h4 class="text-[11px] font-display text-[#F5F5F0] font-light leading-tight">Elevating Modern Luxury.</h4>
            <div class="w-12 h-[1px] bg-white/10"></div>
          </div>
          <div class="absolute bottom-2 left-4 right-4 flex space-x-2 mt-auto">
            <div class="h-8 flex-1 bg-white/[0.02] border border-white/10 rounded p-1 flex flex-col justify-between">
              <div class="w-6 h-1 bg-white/20 rounded-sm"></div>
              <div class="w-8 h-1 bg-white/10 rounded-sm"></div>
            </div>
            <div class="h-8 flex-1 bg-white/[0.02] border border-white/10 rounded p-1 flex flex-col justify-between">
              <div class="w-6 h-1 bg-white/20 rounded-sm"></div>
              <div class="w-8 h-1 bg-white/10 rounded-sm"></div>
            </div>
          </div>
        </div>
      `
    },
    {
      name: "FitCore Gym",
      category: "Fitness Landing Page",
      result: "50k+ Active Members",
      desc: "A bold, high-performance conversion portal designed to drive subscription checkouts.",
      style: "Bold, Energetic, High-Contrast",
      grad: "from-[#080808] to-[#111111]",
      mockup: `
        <div class="w-full h-full flex flex-col p-4 bg-[#050505] border border-white/10 rounded relative overflow-hidden text-left">
          <div class="flex items-center justify-between pb-2 border-b border-white/10">
            <span class="text-[7px] font-mono tracking-widest text-[#D6B981] uppercase font-bold">FIT_CORE</span>
            <span class="text-[6px] text-[#050505] px-2 py-0.5 bg-[#D6B981] rounded font-bold">JOIN</span>
          </div>
          <div class="flex-1 flex flex-col justify-center space-y-1.5 pt-2">
            <h4 class="text-[12px] font-bold text-[#F5F5F0] uppercase italic leading-none">NO LIMITS.</h4>
            <h4 class="text-[8px] font-bold text-[#D6B981] uppercase italic leading-none">PUSH YOUR BOUNDS.</h4>
            <div class="w-12 h-3 bg-white/5 rounded flex items-center justify-center text-[4px] text-[#737373] font-mono font-bold">active_metrics</div>
          </div>
          <div class="w-full h-8 bg-white/[0.02] rounded border border-white/10 mt-auto flex items-end p-1 space-x-1">
            <div class="flex-1 h-[30%] bg-[#D6B981]/20"></div>
            <div class="flex-1 h-[60%] bg-[#D6B981]/40"></div>
            <div class="flex-1 h-[85%] bg-[#D6B981] rounded-sm"></div>
          </div>
        </div>
      `
    },
    {
      name: "Medora Clinic",
      category: "Healthcare Website",
      result: "4.9/5 Patient Rating",
      desc: "A reassuring, clinical digital footprint built to maximize patient appointments.",
      style: "Clean, High-Trust, Professional",
      grad: "from-[#080808] to-[#111111]",
      mockup: `
        <div class="w-full h-full flex flex-col p-4 bg-[#050505] border border-white/10 rounded relative overflow-hidden text-left">
          <div class="flex items-center justify-between pb-2 border-b border-white/10">
            <span class="text-[7px] font-mono tracking-widest text-[#D6B981] uppercase font-semibold">MEDORA</span>
            <span class="w-1.5 h-1.5 rounded-full bg-[#27c93f]"></span>
          </div>
          <div class="flex-1 flex flex-col justify-center space-y-1.5 pt-1">
            <h4 class="text-[9px] font-semibold text-[#F5F5F0] tracking-wide">Modern Medical Excellence</h4>
            <div class="grid grid-cols-2 gap-1.5">
              <div class="h-6 rounded bg-white/3 border border-white/10 p-1 flex flex-col justify-between">
                <span class="text-[3px] text-[#737373]">DOCTORS</span>
                <span class="text-[5px] font-bold text-[#F5F5F0] leading-none">24/7 HELPDESK</span>
              </div>
              <div class="h-6 rounded bg-white/3 border border-white/10 p-1 flex flex-col justify-between">
                <span class="text-[3px] text-[#737373]">APPOINTMENTS</span>
                <span class="text-[5px] font-bold text-[#D6B981] leading-none">BOOK_NOW</span>
              </div>
            </div>
          </div>
          <div class="w-full h-3.5 rounded bg-white/3 border border-white/10 mt-auto flex items-center justify-center text-[4px] text-[#737373] font-mono font-bold">
            ★ ★ ★ ★ ★ Patient-Trusted Clinic
          </div>
        </div>
      `
    },
    {
      name: "EduSpark Academy",
      category: "Education Portal",
      result: "12k+ Enrolments",
      desc: "An intuitive learning dashboard layout structured for students and dynamic courses.",
      style: "Structured, Modern, Friendly",
      grad: "from-[#080808] to-[#111111]",
      mockup: `
        <div class="w-full h-full flex flex-col p-4 bg-[#050505] border border-white/10 rounded relative overflow-hidden text-left">
          <div class="flex items-center justify-between pb-2 border-b border-white/10">
            <span class="text-[7px] font-mono tracking-widest text-[#D6B981] uppercase font-bold">EDUSPARK</span>
            <span class="w-1.5 h-1.5 rounded-full bg-[#D6B981]/30"></span>
          </div>
          <div class="flex-grow pt-2 flex flex-col space-y-1.5">
            <span class="text-[5px] font-mono text-[#737373]">STUDENT_PORTAL</span>
            <div class="w-full h-2 rounded bg-white/10"></div>
            <div class="w-4/5 h-2 rounded bg-white/5"></div>
            <div class="grid grid-cols-3 gap-1 pt-1">
              <span class="h-1.5 rounded-sm bg-[#D6B981]/30"></span>
              <span class="h-1.5 rounded-sm bg-white/5"></span>
              <span class="h-1.5 rounded-sm bg-white/5"></span>
            </div>
          </div>
          <div class="mt-auto h-4 w-full bg-[#D6B981]/10 rounded border border-[#D6B981]/20 flex items-center justify-center text-[5px] text-[#D6B981] font-bold tracking-wider">
            ENTER CLASSROOM
          </div>
        </div>
      `
    },
    {
      name: "UrbanBite Restaurant",
      category: "Restaurant Platform",
      result: "+240% Bookings",
      desc: "A warm, high-end booking landing page created for an artisanal culinary studio.",
      style: "Warm, Stylish, Booking-Focused",
      grad: "from-[#080808] to-[#111111]",
      mockup: `
        <div class="w-full h-full flex flex-col p-4 bg-[#050505] border border-white/10 rounded relative overflow-hidden text-left">
          <div class="flex items-center justify-between pb-2 border-b border-white/10">
            <span class="text-[7px] font-mono tracking-widest text-[#A3A3A3] uppercase">URBANBITE</span>
            <span class="text-[5px] font-mono text-[#D6B981] uppercase">TABLES</span>
          </div>
          <div class="flex-grow flex flex-col justify-center text-center space-y-2 pt-1">
            <span class="text-[4px] uppercase tracking-wider text-[#D6B981]">Artisanal Experience</span>
            <h4 class="text-[10px] font-bold text-[#F5F5F0] uppercase tracking-wider leading-none">The Art of Food.</h4>
            <div class="h-7 w-full bg-white/[0.01] border border-white/10 rounded flex items-center justify-around px-2">
              <span class="w-1 h-1 rounded-full bg-[#D6B981]"></span>
              <span class="w-12 h-1 bg-white/10 rounded"></span>
              <span class="w-5 h-3 bg-[#D6B981]/20 border border-[#D6B981]/30 rounded-sm"></span>
            </div>
          </div>
        </div>
      `
    },
    {
      name: "FinEdge SaaS",
      category: "Finance SaaS Website",
      result: "100M+ TVL Tracking",
      desc: "A secure, high-trust corporate portal mapping complex API tracking modules.",
      style: "Corporate, Clean, Secure",
      grad: "from-[#080808] to-[#111111]",
      mockup: `
        <div class="w-full h-full flex flex-col p-4 bg-[#050505] border border-white/10 rounded relative overflow-hidden text-left">
          <div class="flex items-center justify-between pb-2 border-b border-white/10">
            <span class="text-[7px] font-mono tracking-widest text-[#D6B981] uppercase font-bold">FIN_EDGE</span>
            <div class="flex space-x-0.5">
              <span class="w-0.8 h-1.5 bg-[#D6B981]/40"></span>
              <span class="w-0.8 h-2.5 bg-[#D6B981]/60"></span>
              <span class="w-0.8 h-3.5 bg-[#D6B981]"></span>
            </div>
          </div>
          <div class="flex-1 flex flex-col justify-center space-y-1.5 pt-1">
            <div class="flex justify-between items-center leading-none">
              <span class="text-[4px] font-mono text-[#737373] uppercase font-bold">ASSETS_UNDER_MNGT</span>
              <span class="text-[6px] text-[#27c93f] font-mono">+$24.4k</span>
            </div>
            <h4 class="text-[12px] font-mono text-[#F5F5F0] font-bold leading-none">$143.9M</h4>
            <div class="w-full h-1 bg-white/5 rounded overflow-hidden">
              <div class="h-full w-3/4 bg-[#D6B981]"></div>
            </div>
          </div>
        </div>
      `
    }
  ];

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      gsap.fromTo('.project-card', 
        { opacity: 0, y: 20 },
        { 
          opacity: 1, 
          y: 0, 
          duration: 0.6, 
          stagger: 0.08,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: '.projects-grid',
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    }
  });
</script>

<section 
  id="work" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#0D0D0D]"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title Section -->
    <div class="flex flex-col md:flex-row md:items-end justify-between gap-6">
      <div class="flex flex-col text-left space-y-4 max-w-xl">
        <span class="text-xs font-bold uppercase tracking-[0.3em] text-[#D6B981] font-display">SELECTED CASES</span>
        <h2 class="text-3xl md:text-5xl font-bold font-display uppercase text-[#F5F5F0] tracking-wide leading-tight">
          Websites designed<br />to deliver results.
        </h2>
      </div>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed max-w-sm text-left">
        We bridge visual design and strategic engineering. Explore our latest web projects crafted to convert visitors into clients.
      </p>
    </div>

    <!-- 6-Project Grid -->
    <div class="projects-grid grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      {#each projects as project}
        <div class="project-card opacity-0 group flex flex-col bg-[#050505] rounded border border-white/10 overflow-hidden transition-all duration-300 hover:border-[#D6B981]/40 hover:-translate-y-1">
          
          <!-- Web Mockup Preview Container -->
          <div class="relative w-full aspect-[1.3] bg-gradient-to-tr {project.grad} p-6 flex items-center justify-center overflow-hidden border-b border-white/10">
            <div class="w-full h-full transform group-hover:scale-[1.02] transition-transform duration-500 ease-out z-10">
              {@html project.mockup}
            </div>
            <!-- Vignette Backdrop -->
            <div class="absolute inset-0 bg-gradient-to-t from-[#050505]/80 via-transparent to-transparent z-20 pointer-events-none"></div>
          </div>

          <!-- Description Section -->
          <div class="p-6 flex-1 flex flex-col justify-between space-y-4 text-left">
            <div class="space-y-2">
              <div class="flex items-center justify-between leading-none">
                <span class="text-[9px] font-mono tracking-widest text-[#D6B981] uppercase font-bold">{project.category}</span>
                <span class="text-[9px] font-mono text-[#D6B981] bg-[#D6B981]/5 border border-[#D6B981]/20 px-2.5 py-0.5 rounded font-semibold">{project.result}</span>
              </div>
              <h3 class="text-base font-bold font-display text-[#F5F5F0] group-hover:text-[#D6B981] transition-colors duration-300">
                {project.name}
              </h3>
              <p class="text-xs text-[#A3A3A3] font-light leading-relaxed">
                {project.desc}
              </p>
            </div>

            <!-- Specs & Trigger Button -->
            <div class="flex items-center justify-between pt-3 border-t border-white/10 leading-none">
              <span class="text-[8px] font-mono text-[#737373] uppercase tracking-widest">{project.style}</span>
              <a 
                href="#contact" 
                class="inline-flex items-center text-[9px] font-bold uppercase tracking-[0.18em] text-[#A3A3A3] group-hover:text-[#D6B981] transition-all duration-300"
                aria-label="View Project Details"
              >
                <span>View Project</span>
                <ArrowUpRight class="w-3.5 h-3.5 ml-1" />
              </a>
            </div>
          </div>

        </div>
      {/each}
    </div>

  </div>
</section>
