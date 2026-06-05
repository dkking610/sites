<script>
  import './layout.css';
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';
  import { page } from '$app/stores';
  import Header from '$lib/components/Header.svelte';
  import BackgroundEffects from '$lib/components/BackgroundEffects.svelte';
  import favicon from '$lib/assets/favicon.svg';

  let { children } = $props();

  let lenisInstance;
  let isDashboard = $derived($page.url.pathname.startsWith('/dashboard'));

  onMount(async () => {
    if (browser) {
      // Dynamic import to prevent SSR execution failures
      const Lenis = (await import('lenis')).default;
      const { gsap } = await import('gsap');
      const { ScrollTrigger } = await import('gsap/ScrollTrigger');

      gsap.registerPlugin(ScrollTrigger);

      lenisInstance = new Lenis({
        duration: 1.2,
        easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
        orientation: 'vertical',
        gestureOrientation: 'vertical',
        smoothWheel: true
      });

      function RAF(time) {
        lenisInstance.raf(time);
        requestAnimationFrame(RAF);
      }

      requestAnimationFrame(RAF);

      // Connect ScrollTrigger directly to Lenis scrolling system
      lenisInstance.on('scroll', ScrollTrigger.update);

      gsap.ticker.add((time) => {
        lenisInstance.raf(time * 1000);
      });

      gsap.ticker.lagSmoothing(0);
    }

    return () => {
      if (lenisInstance) lenisInstance.destroy();
    };
  });
</script>

<svelte:head>
  <link rel="icon" href={favicon} />
</svelte:head>

<div class="relative min-h-screen bg-[#050505] overflow-hidden font-sans text-[#F5F5F0]">
  <!-- Global Gradient & Spotlight Backdrop -->
  <BackgroundEffects />
  
  {#if !isDashboard}
    <Header />
  {/if}
  
  <main class="relative z-10 w-full">
    {@render children()}
  </main>
</div>
