<script>
  import Star from '@lucide/svelte/icons/star';
  import Quote from '@lucide/svelte/icons/quote';

  const reviews = [
    {
      name: "Aisha Raman",
      role: "Founder, Aura Studio",
      initials: "AR",
      quote: "VinSite made our brand look instantly more professional. The website feels premium, fast, and easy to use."
    },
    {
      name: "Daniel Lee",
      role: "Director, UrbanNest",
      initials: "DL",
      quote: "The design quality helped us explain our services clearly and get more enquiries from customers."
    },
    {
      name: "Priya Menon",
      role: "Business Consultant",
      initials: "PM",
      quote: "Clean process, modern visuals, and a final website that actually feels built for business."
    }
  ];
</script>

<section 
  id="reviews" 
  class="relative w-full py-24 md:py-32 px-6 md:px-12 xl:px-24 border-b border-white/10 bg-[#0D0D0D] overflow-hidden"
>
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Title -->
    <div class="flex flex-col items-center text-center space-y-4 max-w-xl mx-auto">
      <span class="text-xs font-bold uppercase tracking-[0.3em] text-[#D6B981] font-display">TESTIMONIALS</span>
      <h2 class="text-3xl md:text-5xl font-bold font-display uppercase tracking-wide text-[#F5F5F0] leading-tight">
        WHAT CLIENTS SAY
      </h2>
      <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed max-w-md">
        What clients should feel after seeing your brand's digital footprint.
      </p>
    </div>

    <!-- Review Cards Grid -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
      {#each reviews as review}
        <div class="p-8 rounded bg-[#080808] border border-white/10 flex flex-col justify-between space-y-8 hover:border-[#D6B981]/30 transition-all duration-300 relative overflow-hidden group">
          
          <!-- Decorative Quote Icon Backdrop -->
          <div class="absolute -right-4 -top-4 text-white/5 opacity-[0.015] group-hover:opacity-[0.03] transition-opacity duration-300 pointer-events-none">
            <Quote class="w-32 h-32" />
          </div>

          <!-- Rating Stars & Quote -->
          <div class="space-y-6 text-left relative z-10">
            <div class="flex items-center space-x-1">
              {#each Array(5) as _}
                <Star class="w-3.5 h-3.5 text-[#D6B981] fill-[#D6B981]" />
              {/each}
            </div>
            
            <p class="text-xs sm:text-sm text-[#A3A3A3] font-light leading-relaxed italic">
              "{review.quote}"
            </p>
          </div>

          <!-- User Profile Details -->
          <div class="flex items-center space-x-4 border-t border-white/10 pt-6 text-left relative z-10">
            <!-- Initials Avatar Badge -->
            <div class="w-10 h-10 rounded-full bg-[#111111] border border-white/10 flex items-center justify-center shadow-md shrink-0">
              <span class="text-xs font-bold text-[#D6B981] font-mono tracking-wider">{review.initials}</span>
            </div>
            <div>
              <h4 class="text-xs font-bold text-[#F5F5F0] tracking-wide">{review.name}</h4>
              <p class="text-[10px] text-[#737373] font-mono leading-none mt-1">{review.role}</p>
            </div>
          </div>

        </div>
      {/each}
    </div>

  </div>
</section>
