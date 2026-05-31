<script>
  import { onMount } from 'svelte';
  import { browser } from '$app/environment';

  let mouseX = $state(-500);
  let mouseY = $state(-500);
  
  onMount(() => {
    if (!browser) return;
    
    const handleMouseMove = (e) => {
      mouseX = e.clientX;
      mouseY = e.clientY;
    };
    
    window.addEventListener('mousemove', handleMouseMove);
    return () => {
      window.removeEventListener('mousemove', handleMouseMove);
    };
  });
</script>

<div class="fixed inset-0 w-full h-full pointer-events-none overflow-hidden z-0 bg-[#050505]">
  
  <!-- 1. Faint Grid Pattern Backdrop (5% opacity) -->
  <div class="absolute inset-0 w-full h-full opacity-[0.05] bg-[linear-gradient(rgba(255,255,255,0.03)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.03)_1px,transparent_1px)] bg-[size:48px_48px] [mask-image:radial-gradient(ellipse_at_center,black_70%,transparent_100%)]"></div>

  <!-- 2. Subtle Dark Radial Gradient Backdrop -->
  <div class="absolute inset-0 w-full h-full bg-[radial-gradient(circle_at_70%_35%,rgba(214,185,129,0.02)_0%,rgba(5,5,5,0)_60%)]"></div>

  <!-- 3. Soft Spotlight behind the Hero Visual only (top right area, warm gold/cream tone) -->
  <div class="absolute top-[10%] right-[5%] w-[45vw] h-[45vw] max-w-[600px] rounded-full bg-[#D6B981]/3 filter blur-[120px] pointer-events-none"></div>

  <!-- 4. Soft Interactive Mouse Glow (Warm Gold tint) -->
  {#if browser}
    <div 
      class="absolute w-[400px] h-[400px] rounded-full bg-[#D6B981]/1 filter blur-[100px] transition-transform duration-[700ms] ease-out -translate-x-1/2 -translate-y-1/2"
      style="left: {mouseX}px; top: {mouseY}px;"
    ></div>
  {/if}

</div>
