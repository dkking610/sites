<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import Menu from '@lucide/svelte/icons/menu';
  import X from '@lucide/svelte/icons/x';

  let navLinks = [
    { name: 'Home', href: '#home' },
    { name: 'Work', href: '#work' },
    { name: 'Services', href: '#services' },
    { name: 'Process', href: '#process' },
    { name: 'Pricing', href: '#pricing' },
    { name: 'Reviews', href: '#reviews' },
    { name: 'Contact', href: '#contact' }
  ];

  let isMobileMenuOpen = $state(false);

  function toggleMobileMenu() {
    isMobileMenuOpen = !isMobileMenuOpen;
  }

  onMount(async () => {
    if (browser) {
      const { gsap } = await import('gsap');
      
      const items = document.querySelectorAll('.nav-link');
      items.forEach(item => {
        const line = item.querySelector('.nav-line');
        item.addEventListener('mouseenter', () => {
          gsap.killTweensOf(line);
          gsap.fromTo(line, 
            { width: '0%', left: '0%' },
            { width: '100%', duration: 0.25, ease: 'power1.out' }
          );
        });
        item.addEventListener('mouseleave', () => {
          gsap.killTweensOf(line);
          gsap.to(line, { 
            width: '0%', 
            left: '100%', 
            duration: 0.25, 
            ease: 'power1.inOut', 
            onComplete: () => {
              gsap.set(line, { left: '0%' });
            }
          });
        });
      });

      window.addEventListener('scroll', () => {
        const header = document.getElementById('global-header');
        if (window.scrollY > 30) {
          header.classList.add('bg-[#050505]/85', 'backdrop-blur-md', 'border-b', 'border-white/10', 'py-3.5');
          header.classList.remove('py-5', 'bg-transparent', 'border-transparent');
        } else {
          header.classList.remove('bg-[#050505]/85', 'backdrop-blur-md', 'border-b', 'border-white/10', 'py-3.5');
          header.classList.add('py-5', 'bg-transparent', 'border-transparent');
        }
      });
    }
  });
</script>

<header 
  id="global-header" 
  class="fixed top-0 left-0 w-full z-50 transition-all duration-300 py-5 px-6 md:px-12 xl:px-24 flex items-center justify-between border-b border-transparent"
>
  <!-- Logo Section (Sharp Minimal V Mark) -->
  <a href="#home" class="flex items-center space-x-2 group">
    <div class="relative w-8 h-8 flex items-center justify-center rounded bg-white/5 border border-white/10 transition-colors duration-300 group-hover:border-[#D6B981]/40">
      <svg class="w-3.5 h-3.5 text-[#D6B981]" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M4 4L12 20L20 4" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
    </div>
    <span class="text-sm font-bold font-display tracking-[0.25em] text-[#F5F5F0] uppercase">
      Vin<span class="text-[#D6B981]">Site</span>
    </span>
  </a>

  <!-- Desktop Navigation -->
  <nav class="hidden lg:flex items-center space-x-6 xl:space-x-8">
    {#each navLinks as link}
      <a 
        href={link.href} 
        class="nav-link relative py-1 text-[10px] uppercase tracking-[0.25em] text-[#A3A3A3] hover:text-[#F5F5F0] font-medium transition-colors duration-300"
      >
        {link.name}
        <span class="nav-line absolute bottom-0 left-0 w-0 h-[1.5px] bg-[#D6B981]"></span>
      </a>
    {/each}
  </nav>

  <!-- CTA Button & Mobile Trigger -->
  <div class="flex items-center space-x-4">
    <a 
      href="#contact" 
      class="hidden sm:inline-flex items-center justify-center px-5 py-2.5 rounded text-[10px] font-bold uppercase tracking-[0.2em] text-[#050505] bg-[#D6B981] hover:bg-[#C9A96A] transition-all duration-300 border border-transparent shadow-sm"
    >
      Start a Project
    </a>

    <!-- Mobile Menu Button -->
    <button 
      class="lg:hidden p-2 text-[#A3A3A3] hover:text-[#F5F5F0] transition-colors"
      onclick={toggleMobileMenu}
      aria-label="Toggle Menu"
    >
      {#if isMobileMenuOpen}
        <X class="w-5 h-5" />
      {:else}
        <Menu class="w-5 h-5" />
      {/if}
    </button>
  </div>
</header>

<!-- Mobile Menu Overlay -->
{#if isMobileMenuOpen}
  <!-- svelte-ignore a11y_click_events_have_key_events -->
  <!-- svelte-ignore a11y_no_static_element_interactions -->
  <div 
    class="fixed inset-0 z-40 bg-[#050505]/98 backdrop-blur-xl flex flex-col justify-center items-center lg:hidden"
    onclick={toggleMobileMenu}
  >
    <nav class="flex flex-col items-center space-y-6 text-center">
      {#each navLinks as link}
        <a 
          href={link.href} 
          class="text-sm uppercase tracking-[0.2em] text-[#A3A3A3] hover:text-[#D6B981] transition-colors font-display"
        >
          {link.name}
        </a>
      {/each}
      <a 
        href="#contact" 
        class="mt-6 inline-flex items-center justify-center px-8 py-3.5 rounded text-xs font-bold uppercase tracking-[0.2em] text-[#050505] bg-[#D6B981] hover:bg-[#C9A96A] transition-colors"
      >
        Start a Project
      </a>
    </nav>
  </div>
{/if}
