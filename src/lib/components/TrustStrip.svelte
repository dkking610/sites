<script>
  const logos = [
    "NovaTech",
    "Aura Studio",
    "Medika",
    "UrbanNest",
    "EduCore",
    "Finora"
  ];
  
  const scrollLogos = [...logos, ...logos, ...logos];
</script>

<section 
  id="trust" 
  class="relative w-full py-8 bg-[#050505] border-b border-white/10 overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col items-center space-y-3.5">
    
    <!-- Title Tagline -->
    <span class="text-[9px] font-semibold uppercase tracking-[0.25em] text-[#737373] font-display">
      DESIGNED FOR AMBITIOUS BRANDS
    </span>
    
    <!-- Infinite Scrolling Marquee -->
    <div class="w-full relative flex items-center overflow-hidden py-2">
      <!-- Gradient Masks -->
      <div class="absolute left-0 top-0 bottom-0 w-20 bg-gradient-to-r from-[#050505] to-transparent z-10 pointer-events-none"></div>
      <div class="absolute right-0 top-0 bottom-0 w-20 bg-gradient-to-l from-[#050505] to-transparent z-10 pointer-events-none"></div>
      
      <div class="marquee-inner flex items-center space-x-12 sm:space-x-16 md:space-x-20">
        {#each scrollLogos as logo}
          <div class="flex items-center space-x-2 shrink-0">
            <span class="w-1 h-1 rounded-full bg-[#D6B981]/50"></span>
            <span class="text-sm font-semibold font-display tracking-wider text-[#737373] hover:text-[#F5F5F0] transition-colors duration-300 cursor-default">
              {logo}
            </span>
          </div>
        {/each}
      </div>
    </div>
    
  </div>
</section>

<style>
  @keyframes marquee {
    0% { transform: translateX(0); }
    100% { transform: translateX(-33.333%); }
  }

  .marquee-inner {
    display: flex;
    white-space: nowrap;
    animation: marquee 28s linear infinite;
    width: max-content;
  }
</style>
