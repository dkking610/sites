<script>
  import ArrowUpRight from '@lucide/svelte/icons/arrow-up-right';

  const projects = [
    {
      id: 1,
      title: "Hillside Residence",
      subtitle: "Residential Complex",
      location: "Beverly Hills, California",
      year: "2025",
      desc: "A luxury multi-terraced residential structure blending seamlessly with the contours of the landscape.",
      accent: "from-brand-purple/25 to-transparent",
      svgPath: "M 15,85 Q 50,15 85,85 Z M 5,65 L 95,65 M 30,50 L 70,50 M 50,5 L 50,95"
    },
    {
      id: 2,
      title: "Nexus Tower",
      subtitle: "Commercial Core",
      location: "Dubai Business Bay",
      year: "2026",
      desc: "A twisting commercial skyscraper utilizing solar glass facades and central aerodynamic ventilation holes.",
      accent: "from-brand-orange/25 to-transparent",
      svgPath: "M 25,95 L 45,5 L 55,5 L 75,95 Z M 30,70 L 70,70 M 35,45 L 65,45 M 40,20 L 60,20"
    },
    {
      id: 3,
      title: "Serenity Villa",
      subtitle: "Luxury Residential",
      location: "Queenstown, New Zealand",
      year: "2025",
      desc: "A series of minimal, glass-and-steel villas hanging out over the peaks of Lake Wakatipu.",
      accent: "from-brand-purple/25 to-transparent",
      svgPath: "M 5,85 Q 25,45 50,85 Q 75,45 95,85 M 25,65 A 15,15 0 0,1 75,65 M 50,30 L 50,85"
    },
    {
      id: 4,
      title: "Northpoint Office",
      subtitle: "Commercial Headquarters",
      location: "Manchester, UK",
      year: "2026",
      desc: "An eco-conscious office park featuring integrated moss walls and self-sustaining rainwater circuits.",
      accent: "from-brand-orange/25 to-transparent",
      svgPath: "M 10,90 L 10,10 L 90,10 L 90,90 Z M 10,35 L 90,35 M 10,65 L 90,65 M 45,10 L 45,90"
    },
    {
      id: 5,
      title: "Azure Cultural Hall",
      subtitle: "Cultural Pavilion",
      location: "Marina Center, Singapore",
      year: "2027",
      desc: "A public performing arts center showcasing a massive dome structure optimized for spatial acoustics.",
      accent: "from-brand-purple/25 to-transparent",
      svgPath: "M 10,90 C 10,30 90,30 90,90 Z M 30,90 C 30,60 70,60 70,90 Z M 50,10 L 50,90"
    },
    {
      id: 6,
      title: "Meridian Hotel",
      subtitle: "Hospitality Retreat",
      location: "Uluwatu, Bali, Indonesia",
      year: "2026",
      desc: "An ultra-premium cliffside resort featuring cantilevered swimming pools extending over the ocean.",
      accent: "from-brand-orange/25 to-transparent",
      svgPath: "M 10,70 Q 50,15 90,70 L 90,95 L 10,95 Z M 30,70 L 30,95 M 70,70 L 70,95 M 50,15 L 50,95"
    }
  ];

  let cardElements = [];

  function handleMouseMove(e, index) {
    const card = cardElements[index];
    if (!card) return;

    const rect = card.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    const centerX = rect.width / 2;
    const centerY = rect.height / 2;

    const rotateX = ((centerY - y) / centerY) * 10;
    const rotateY = ((x - centerX) / centerX) * 10;

    card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.03, 1.03, 1.03)`;
    
    const glare = card.querySelector('.glare');
    if (glare) {
      glare.style.opacity = '1';
      glare.style.background = `radial-gradient(circle at ${x}px ${y}px, rgba(255, 255, 255, 0.08) 0%, transparent 65%)`;
    }
  }

  function handleMouseLeave(index) {
    const card = cardElements[index];
    if (!card) return;

    card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)';
    
    const glare = card.querySelector('.glare');
    if (glare) {
      glare.style.opacity = '0';
    }
  }
</script>

<section 
  id="portfolios" 
  class="relative w-full py-24 px-6 md:px-12 xl:px-24 border-b border-white/5 bg-space-800"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-12">
    
    <!-- Heading Row -->
    <div class="flex flex-col md:flex-row md:items-end justify-between gap-4">
      <div class="flex flex-col space-y-2 text-left">
        <span class="text-xs font-bold uppercase tracking-[0.3em] text-brand-orange font-display">CURATED VISIONS</span>
        <h2 class="text-3xl md:text-5xl font-extrabold font-display uppercase text-white tracking-widest">
          FEATURED PROJECTS
        </h2>
      </div>
      <a 
        href="#portfolios" 
        class="group text-xs font-bold uppercase tracking-[0.2em] text-gray-400 hover:text-white flex items-center space-x-2 transition-colors duration-300"
      >
        <span>VIEW ALL PROJECTS</span>
        <span class="group-hover:translate-x-1.5 transition-transform duration-300">→</span>
      </a>
    </div>

    <!-- 6-Column Card Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
      {#each projects as project, index}
        <!-- svelte-ignore a11y_no_static_element_interactions -->
        <div 
          bind:this={cardElements[index]}
          onmousemove={(e) => handleMouseMove(e, index)}
          onmouseleave={() => handleMouseLeave(index)}
          class="group relative flex flex-col h-[530px] rounded-3xl overflow-hidden glassmorphism transition-all duration-250 ease-out cursor-pointer hover:border-white/15"
        >
          <!-- Glare Overlay -->
          <div class="glare absolute inset-0 pointer-events-none opacity-0 transition-opacity duration-300"></div>

          <!-- Architectural Preview (Holographic Blueprint Style) -->
          <div class="relative w-full h-[280px] bg-space-900 border-b border-white/5 flex items-center justify-center overflow-hidden">
            <div class={`absolute inset-0 bg-gradient-to-t ${project.accent} opacity-50`}></div>
            <div class="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.015)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.015)_1px,transparent_1px)] bg-[size:20px_20px] bg-center"></div>

            <!-- Glowing SVG Graphic -->
            <svg class="relative z-10 w-2/3 h-2/3 text-gray-500/25 group-hover:text-white transition-colors duration-500" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <path d={project.svgPath} class="filter drop-shadow-[0_0_10px_rgba(255,255,255,0.08)] group-hover:drop-shadow-[0_0_15px_rgba(168,85,247,0.45)] transition-all duration-500" />
              <text x="5" y="15" fill="currentColor" fill-opacity="0.4" font-family="monospace" font-size="4">AXIS: Z_LOC_PRJ</text>
              <text x="5" y="95" fill="currentColor" fill-opacity="0.4" font-family="monospace" font-size="4">SYS_REF_v3.0</text>
              <text x="80" y="15" fill="currentColor" fill-opacity="0.4" font-family="monospace" font-size="4">{project.year}</text>
            </svg>

            <!-- Floating Year Tag -->
            <span class="absolute top-4 right-4 text-[9px] font-mono uppercase px-2.5 py-1 rounded-md bg-white/5 border border-white/10 text-gray-400">
              {project.year}
            </span>
          </div>

          <!-- Card Details -->
          <div class="flex-grow p-6 flex flex-col justify-between text-left relative">
            <div class="space-y-2">
              <span class="text-[9px] font-mono text-brand-orange tracking-widest uppercase">{project.location}</span>
              <h3 class="text-xl font-bold font-display text-white group-hover:text-brand-purple transition-colors duration-300">
                {project.title}
                <span class="block text-xs font-light text-gray-400 mt-1">{project.subtitle}</span>
              </h3>
              <p class="text-xs text-gray-400 leading-relaxed font-light line-clamp-3">
                {project.desc}
              </p>
            </div>

            <!-- Bottom Row with Trigger Arrow -->
            <div class="flex items-center justify-between pt-4 border-t border-white/5">
              <span class="text-[9px] font-mono text-gray-500 uppercase">MODEL_0{project.id}</span>
              <div class="w-8 h-8 rounded-full border border-white/10 flex items-center justify-center text-gray-400 group-hover:text-white group-hover:bg-gradient-to-r group-hover:from-brand-purple group-hover:to-brand-orange group-hover:border-transparent group-hover:scale-110 transition-all duration-300">
                <ArrowUpRight class="w-4 h-4" />
              </div>
            </div>
          </div>
        </div>
      {/each}
    </div>

  </div>
</section>
