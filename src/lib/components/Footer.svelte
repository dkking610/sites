<script>
  import ArrowUp from '@lucide/svelte/icons/arrow-up';

  function scrollToTop() {
    if (typeof window !== 'undefined') {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }
</script>

<footer id="contact" class="relative w-full bg-[#050505] border-t border-white/10 pt-16 px-6 md:px-12 xl:px-24">
  
  <div class="w-full max-w-7xl mx-auto flex flex-col space-y-16">
    
    <!-- Footer Links Directory (6 Columns) -->
    <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-8 text-left">
      
      <!-- Col 1: Branding & Socials -->
      <div class="col-span-2 md:col-span-3 lg:col-span-1 flex flex-col space-y-4">
        <!-- Logo -->
        <a href="#home" class="flex items-center space-x-2">
          <div class="w-6 h-6 flex items-center justify-center rounded bg-white/5 border border-white/10 text-[#D6B981]">
            <svg class="w-3 h-3" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M4 4L12 20L20 4" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
          <span class="text-sm font-bold font-display tracking-[0.25em] text-[#F5F5F0] uppercase">
            Vin<span class="text-[#D6B981]">Site</span>
          </span>
        </a>
        
        <p class="text-xs text-[#737373] font-light leading-relaxed">
          VinSite creates premium websites for ambitious brands that want to look professional, build trust, and grow online.
        </p>
        
        <!-- Socials -->
        <div class="flex items-center space-x-2.5 pt-1">
          <!-- LinkedIn -->
          <a href="https://linkedin.com" target="_blank" rel="noopener noreferrer" class="p-2 rounded bg-white/3 border border-white/5 hover:border-[#D6B981] text-[#737373] hover:text-[#F5F5F0] transition-colors duration-300" aria-label="LinkedIn">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/>
              <rect x="2" y="9" width="4" height="12"/>
              <circle cx="4" cy="4" r="2"/>
            </svg>
          </a>
          <!-- Instagram -->
          <a href="https://instagram.com" target="_blank" rel="noopener noreferrer" class="p-2 rounded bg-white/3 border border-white/5 hover:border-[#D6B981] text-[#737373] hover:text-[#F5F5F0] transition-colors duration-300" aria-label="Instagram">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="2" y="2" width="20" height="20" rx="5" ry="5"/>
              <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/>
              <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/>
            </svg>
          </a>
          <!-- Behance -->
          <a href="https://behance.net" target="_blank" rel="noopener noreferrer" class="p-2 rounded bg-white/3 border border-white/5 hover:border-[#D6B981] text-[#737373] hover:text-[#F5F5F0] transition-colors duration-300" aria-label="Behance">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 20a8 8 0 1 0 0-16 8 8 0 0 0 0 16z"/>
              <path d="M9 10h4a1.5 1.5 0 0 1 0 3H9v-3z" fill="currentColor" fill-opacity="0.1"/>
              <path d="M9 13h4a1.5 1.5 0 0 1 0 3H9v-3z" fill="currentColor" fill-opacity="0.1"/>
              <path d="M9 8h4.5M9 11h4.5M15 9.5h3.5"/>
            </svg>
          </a>
          <!-- GitHub -->
          <a href="https://github.com" target="_blank" rel="noopener noreferrer" class="p-2 rounded bg-white/3 border border-white/5 hover:border-[#D6B981] text-[#737373] hover:text-[#F5F5F0] transition-colors duration-300" aria-label="GitHub">
            <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/>
            </svg>
          </a>
        </div>
      </div>

      <!-- Col 2: Company -->
      <div class="flex flex-col space-y-3">
        <h4 class="text-[10px] font-bold font-mono tracking-widest text-[#F5F5F0] uppercase">STUDIO</h4>
        <nav class="flex flex-col space-y-2 text-xs">
          <a href="#home" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Home</a>
          <a href="#work" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Selected Work</a>
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Capabilities</a>
          <a href="#process" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Process</a>
          <a href="#pricing" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Pricing Packages</a>
        </nav>
      </div>

      <!-- Col 3: Services -->
      <div class="flex flex-col space-y-3">
        <h4 class="text-[10px] font-bold font-mono tracking-widest text-[#F5F5F0] uppercase">SERVICES</h4>
        <nav class="flex flex-col space-y-2 text-xs">
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Custom Web Design</a>
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Landing Pages</a>
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Business Websites</a>
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Creative Portfolios</a>
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">UI/UX Wireframing</a>
          <a href="#services" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Website Redesign</a>
        </nav>
      </div>

      <!-- Col 4: Projects -->
      <div class="flex flex-col space-y-3">
        <h4 class="text-[10px] font-bold font-mono tracking-widest text-[#F5F5F0] uppercase">WORK</h4>
        <nav class="flex flex-col space-y-2 text-xs">
          <a href="#work" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">LuxeNest Interiors</a>
          <a href="#work" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">FitCore Gym</a>
          <a href="#work" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Medora Clinic</a>
          <a href="#work" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">EduSpark Academy</a>
          <a href="#work" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">UrbanBite Restaurant</a>
        </nav>
      </div>

      <!-- Col 5: Resources -->
      <div class="flex flex-col space-y-3">
        <h4 class="text-[10px] font-bold font-mono tracking-widest text-[#F5F5F0] uppercase">RESOURCES</h4>
        <nav class="flex flex-col space-y-2 text-xs">
          <a href="#faq" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">FAQs</a>
          <a href="#home" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Client Reviews</a>
          <a href="#home" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">Audit Form</a>
          <a href="#home" class="text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors">LinkedIn Case Study</a>
        </nav>
      </div>

      <!-- Col 6: Contact -->
      <div class="flex flex-col space-y-3">
        <h4 class="text-[10px] font-bold font-mono tracking-widest text-[#F5F5F0] uppercase">CONTACT</h4>
        <div class="flex flex-col space-y-2 text-xs text-[#A3A3A3]">
          <p class="leading-relaxed">Available Worldwide for Remote Projects</p>
          <a href="mailto:hello@vinsite.studio" class="hover:text-[#F5F5F0] transition-colors">hello@vinsite.studio</a>
          <a href="#contact" class="hover:text-[#F5F5F0] transition-colors font-semibold">Start a Project</a>
        </div>
      </div>

    </div>

    <!-- Bottom-most Bar -->
    <div class="flex flex-col sm:flex-row items-center justify-between gap-4 py-8 border-t border-white/10">
      
      <!-- Copyright & Privacy -->
      <div class="flex flex-wrap items-center gap-4 md:gap-8 text-[9px] text-[#737373] font-mono uppercase tracking-wider">
        <span>© 2026 VINSITE. ALL RIGHTS RESERVED.</span>
        <a href="#home" class="hover:text-[#F5F5F0] transition-colors">Privacy Policy</a>
        <a href="#home" class="hover:text-[#F5F5F0] transition-colors">Terms of Use</a>
        <a href="#home" class="hover:text-[#F5F5F0] transition-colors">Cookie Policy</a>
      </div>

      <!-- Scroll to Top Button -->
      <button 
        onclick={scrollToTop}
        class="w-8 h-8 rounded border border-white/10 flex items-center justify-center text-[#737373] hover:text-[#F5F5F0] hover:border-[#D6B981] hover:bg-white/5 transition-all duration-300 cursor-pointer"
        aria-label="Scroll to top"
      >
        <ArrowUp class="w-3.5 h-3.5" />
      </button>

    </div>

  </div>
</footer>
