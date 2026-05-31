<script>
  import { onMount, onDestroy } from 'svelte';
  import { browser } from '$app/environment';

  let containerEl;
  let canvasEl;
  let animationFrameId;
  let resizeHandler;
  let mouseMoveHandler;
  let isLoading = $state(true);
  
  let cleanUpThree = () => {};

  onMount(async () => {
    if (!browser || !canvasEl) return;

    // Dynamically import Three.js
    const THREE = await import('three');

    const width = containerEl.clientWidth;
    const height = containerEl.clientHeight;

    // Scene
    const scene = new THREE.Scene();
    
    // Camera
    const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 100);
    camera.position.set(0, 0, 8);

    // Renderer (with transparent background)
    const renderer = new THREE.WebGLRenderer({
      canvas: canvasEl,
      antialias: true,
      alpha: true,
      powerPreference: "high-performance"
    });
    renderer.setSize(width, height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.setClearColor(0x000000, 0); // Transparent

    // Very subtle cream/gold particle swarm (dust specs)
    const particleCount = 15;
    const particleGeo = new THREE.BufferGeometry();
    const positions = new Float32Array(particleCount * 3);
    const originalPositions = [];

    for (let i = 0; i < particleCount; i++) {
      const px = (Math.random() - 0.5) * 5;
      const py = (Math.random() - 0.5) * 3.5;
      const pz = (Math.random() - 0.5) * 1.5;

      positions[i * 3] = px;
      positions[i * 3 + 1] = py;
      positions[i * 3 + 2] = pz;

      originalPositions.push({
        baseX: px,
        baseY: py,
        baseZ: pz,
        speed: 0.05 + Math.random() * 0.08,
        phase: Math.random() * Math.PI * 2
      });
    }

    particleGeo.setAttribute('position', new THREE.BufferAttribute(positions, 3));

    // Simple glowing dot texture
    const pCanvas = document.createElement('canvas');
    pCanvas.width = 16;
    pCanvas.height = 16;
    const pCtx = pCanvas.getContext('2d');
    const pGrad = pCtx.createRadialGradient(8, 8, 0, 8, 8, 8);
    pGrad.addColorStop(0, 'rgba(214, 185, 129, 0.25)'); // Subtle warm gold
    pGrad.addColorStop(1, 'rgba(0, 0, 0, 0)');
    pCtx.fillStyle = pGrad;
    pCtx.fillRect(0, 0, 16, 16);
    const pTexture = new THREE.CanvasTexture(pCanvas);

    const particleMat = new THREE.PointsMaterial({
      size: 0.1,
      map: pTexture,
      transparent: true,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    });

    const swarm = new THREE.Points(particleGeo, particleMat);
    swarm.matrixAutoUpdate = false;
    swarm.updateMatrix();
    scene.add(swarm);

    // Mouse tracking for soft parallax drift
    let mouseX = 0;
    let mouseY = 0;
    let targetX = 0;
    let targetY = 0;

    mouseMoveHandler = (e) => {
      const rect = containerEl.getBoundingClientRect();
      mouseX = ((e.clientX - rect.left) / rect.width - 0.5) * 0.25;
      mouseY = ((e.clientY - rect.top) / rect.height - 0.5) * 0.25;
    };
    window.addEventListener('mousemove', mouseMoveHandler);

    resizeHandler = () => {
      if (!containerEl) return;
      const w = containerEl.clientWidth;
      const h = containerEl.clientHeight;
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    };
    window.addEventListener('resize', resizeHandler);

    isLoading = false;

    // Clock
    const clock = new THREE.Clock();

    const animate = () => {
      animationFrameId = requestAnimationFrame(animate);

      const delta = clock.getDelta();
      
      targetX += (mouseX - targetX) * 0.05;
      targetY += (mouseY - targetY) * 0.05;

      // Animate particles
      const positionsAttr = swarm.geometry.attributes.position;
      for (let i = 0; i < particleCount; i++) {
        const info = originalPositions[i];
        info.phase += delta * info.speed;
        
        const currY = info.baseY + Math.sin(info.phase) * 0.08;
        const currX = info.baseX + Math.cos(info.phase * 0.4) * 0.05 + (targetX * 0.3);
        const currZ = info.baseZ + (targetY * -0.3);
        
        positionsAttr.setXYZ(i, currX, currY, currZ);
      }
      positionsAttr.needsUpdate = true;
      swarm.updateMatrix();

      renderer.render(scene, camera);
    };

    animate();

    cleanUpThree = () => {
      window.removeEventListener('mousemove', mouseMoveHandler);
      window.removeEventListener('resize', resizeHandler);

      if (animationFrameId) {
        cancelAnimationFrame(animationFrameId);
      }

      scene.traverse((obj) => {
        if (obj.geometry) obj.geometry.dispose();
        if (obj.material) {
          if (Array.isArray(obj.material)) {
            obj.material.forEach((m) => m.dispose());
          } else {
            obj.material.dispose();
          }
        }
      });

      pTexture.dispose();
      renderer.dispose();
    };
  });

  onDestroy(() => {
    cleanUpThree();
  });
</script>

<div 
  bind:this={containerEl}
  class="relative w-full h-[450px] sm:h-[500px] md:h-[580px] lg:h-[620px] flex items-center justify-center select-none"
>
  
  <!-- Transparent Interactive 3D Canvas Background -->
  <canvas 
    bind:this={canvasEl} 
    class="absolute inset-0 w-full h-full z-0 cursor-crosshair pointer-events-none mix-blend-screen"
  ></canvas>

  <!-- Overlapping Mockup Container -->
  <div class="relative w-full h-full max-w-[620px] flex items-center justify-start px-4 z-10">
    
    <!-- 1. Desktop Browser Mockup -->
    <div class="w-[85%] aspect-[1.48] bg-[#050505] border border-white/10 rounded shadow-[0_24px_60px_rgba(0,0,0,0.9)] overflow-hidden flex flex-col relative group transition-transform duration-500 hover:scale-[1.01]">
      
      <!-- Browser Address Bar -->
      <div class="w-full h-7.5 border-b border-white/10 bg-[#0A0A0A] flex items-center px-3.5 justify-between">
        <div class="flex items-center space-x-1.5">
          <span class="w-2 h-2 rounded-full bg-white/10"></span>
          <span class="w-2 h-2 rounded-full bg-white/5"></span>
          <span class="w-2 h-2 rounded-full bg-white/5"></span>
        </div>
        <div class="w-[45%] h-4.5 rounded bg-white/5 border border-white/5 flex items-center justify-center text-[7px] font-mono text-[#737373] tracking-wide">
          luxenest.design/preview
        </div>
        <div class="w-4"></div>
      </div>
      
      <!-- Inside Desktop Mockup (LUXENEST Agency Website) -->
      <div class="flex-1 p-3.5 flex flex-col justify-between bg-[#080808]">
        
        <!-- Mockup Navbar -->
        <div class="flex items-center justify-between border-b border-white/5 pb-2">
          <span class="text-[8px] font-bold font-display tracking-[0.2em] text-[#F5F5F0] uppercase">LUXENEST</span>
          <div class="hidden sm:flex space-x-2 text-[5px] uppercase tracking-wider text-[#A3A3A3]">
            <span>Home</span>
            <span>About</span>
            <span>Work</span>
            <span>Services</span>
            <span>Blog</span>
            <span>Contact</span>
          </div>
          <span class="px-2 py-0.5 rounded-sm bg-[#D6B981] text-[#050505] text-[5px] font-bold uppercase tracking-wider">Explore Project</span>
        </div>
        
        <!-- Mockup Hero & Preview Area -->
        <div class="grid grid-cols-12 gap-3.5 my-auto flex-1 items-center py-2">
          
          <!-- Mockup Left Column -->
          <div class="col-span-6 space-y-2 text-left">
            <h5 class="text-[11px] sm:text-[13px] font-bold text-[#F5F5F0] tracking-tight leading-[1.2] font-display">
              Elevating brands<br/>with powerful<br/>digital experiences.
            </h5>
            <span class="inline-block px-2.5 py-1 rounded-sm border border-white/10 text-[#F5F5F0] text-[5px] font-bold uppercase tracking-wider bg-white/5">
              Explore Project
            </span>
          </div>
          
          <!-- Mockup Right Column (Visual representation of high-end design preview) -->
          <div class="col-span-6 h-full min-h-[90px] rounded border border-white/10 relative overflow-hidden bg-[#0A0A0A] flex items-center justify-center">
            <!-- Simulated luxury background with lamp light effect -->
            <div class="absolute inset-0 bg-[radial-gradient(circle_at_70%_25%,rgba(214,185,129,0.18)_0%,transparent_70%)]"></div>
            <!-- Minimal Sofa outline / wireframe element -->
            <svg class="w-10 h-10 text-[#737373] opacity-60 z-10" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2">
              <path d="M4 18h16M4 14h16M2 14v4M22 14v4M6 10h12v4H6z" />
            </svg>
            <!-- Mock lamp silhouette -->
            <div class="absolute right-[25%] top-[10%] w-0.5 h-10 bg-white/20"></div>
            <div class="absolute right-[22%] top-[30%] w-2.5 h-1.5 rounded-t bg-[#D6B981]/80"></div>
          </div>

        </div>

        <!-- Mockup Footer Stats Row -->
        <div class="flex items-center justify-between border-t border-white/5 pt-2 text-[5px]">
          <div class="text-[#737373] font-light max-w-[120px] text-left leading-tight">
            We design digital experiences that drive results.
          </div>
          <div class="flex space-x-3.5 text-right font-mono text-[#F5F5F0]">
            <div>
              <span class="block font-bold">120+</span>
              <span class="text-[4px] text-[#737373]">Projects Completed</span>
            </div>
            <div>
              <span class="block font-bold">96%</span>
              <span class="text-[4px] text-[#737373]">Client Satisfaction</span>
            </div>
            <div>
              <span class="block font-bold">2.5x</span>
              <span class="text-[4px] text-[#737373]">Average Growth</span>
            </div>
          </div>
        </div>

      </div>
    </div>

    <!-- 2. Overlapping Mobile Preview Mockup (Placed Overlapping Right) -->
    <div class="absolute right-[3%] bottom-[12%] w-[22%] aspect-[0.52] bg-[#050505] border border-white/16 rounded-[18px] p-1 shadow-2xl z-20 flex flex-col overflow-hidden transition-transform duration-500 hover:-translate-y-0.5">
      <div class="w-full h-full bg-[#080808] rounded-[14px] border border-white/5 overflow-hidden flex flex-col p-1.5 space-y-1.5 justify-between">
        
        <!-- Camera slot -->
        <div class="w-4 h-1.2 rounded-full bg-white/10 mx-auto flex items-center justify-center">
          <div class="w-0.5 h-0.5 rounded-full bg-white/20"></div>
        </div>

        <!-- Brand line -->
        <div class="flex items-center justify-between border-b border-white/5 pb-1">
          <span class="text-[4px] font-bold font-display text-[#F5F5F0]">LN</span>
          <span class="w-1.5 h-1.5 rounded-full bg-[#D6B981]"></span>
        </div>

        <!-- content mockup -->
        <div class="flex-1 flex flex-col justify-center space-y-1">
          <div class="text-[5px] font-bold text-left leading-tight text-[#F5F5F0]">
            Elevating brands with powerful digital experiences.
          </div>
          <!-- lamp thumbnail -->
          <div class="h-10 w-full rounded bg-[#0A0A0A] border border-white/10 relative overflow-hidden flex items-center justify-center">
            <div class="absolute inset-0 bg-[radial-gradient(circle_at_70%_25%,rgba(214,185,129,0.15)_0%,transparent_70%)]"></div>
            <div class="w-2.5 h-2 bg-[#D6B981]/20 border border-[#D6B981]/30 rounded"></div>
          </div>
        </div>

        <!-- CTA button -->
        <div class="w-full py-1 text-center bg-[#D6B981] text-[#050505] text-[4px] font-bold uppercase tracking-wider rounded-sm">
          Explore Project
        </div>
      </div>
    </div>

    <!-- 3. Overlapping Website Traffic Card (+320%) (Floating Top-Right) -->
    <div class="absolute right-[8%] top-[5%] bg-[#080808] border border-white/10 rounded p-2 shadow-2xl flex flex-col z-30 transition-all duration-300 hover:border-[#D6B981]/30">
      <span class="text-[5px] font-mono text-[#737373] tracking-widest uppercase text-left">Website Traffic</span>
      <div class="flex items-baseline space-x-1.5 mt-0.5">
        <h4 class="text-xs font-bold text-[#F5F5F0] font-mono">+320%</h4>
        <span class="text-[4px] text-[#D6B981]">vs last 6 months</span>
      </div>
      <!-- Miniature Sparkline SVG -->
      <svg class="w-16 h-3.5 text-[#D6B981] mt-1.5" viewBox="0 0 100 20" fill="none">
        <path d="M0 15 Q 15 12, 30 14 T 60 7 T 90 2 L 100 1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M0 15 Q 15 12, 30 14 T 60 7 T 90 2 L 100 1 L 100 20 L 0 20 Z" fill="rgba(214,185,129,0.05)" />
      </svg>
    </div>

    <!-- 4. Overlapping Conversions Card (+2.4x) (Floating Bottom-Left) -->
    <div class="absolute -left-[5%] bottom-[15%] bg-[#080808] border border-white/10 rounded p-2.5 shadow-2xl flex flex-col z-30 transition-all duration-300 hover:border-[#D6B981]/30">
      <span class="text-[5px] font-mono text-[#737373] tracking-widest uppercase text-left">Conversions</span>
      <div class="flex items-baseline space-x-1 mt-0.5">
        <h4 class="text-xs font-bold text-[#F5F5F0] font-mono">+2.4x</h4>
        <span class="text-[4px] text-[#737373]">vs last 6 months</span>
      </div>
      <!-- Miniature Bar Chart -->
      <div class="flex items-end space-x-1 h-5 mt-2">
        <div class="w-1 bg-[#737373]/30 h-[20%] rounded-sm"></div>
        <div class="w-1 bg-[#737373]/30 h-[35%] rounded-sm"></div>
        <div class="w-1 bg-[#737373]/30 h-[30%] rounded-sm"></div>
        <div class="w-1 bg-[#D6B981] h-[55%] rounded-sm"></div>
        <div class="w-1 bg-[#D6B981] h-[75%] rounded-sm"></div>
        <div class="w-1 bg-[#D6B981] h-[95%] rounded-sm"></div>
      </div>
    </div>

    <!-- 5. Overlapping Page Speed Card (98) (Floating Bottom-Right) -->
    <div class="absolute right-[12%] bottom-[2%] bg-[#080808] border border-white/10 rounded p-2 px-2.5 shadow-2xl flex items-center space-x-2 z-30 transition-all duration-300 hover:border-[#D6B981]/30">
      <div class="relative w-6 h-6 flex items-center justify-center">
        <!-- Radial Speed Circle -->
        <svg class="w-full h-full transform -rotate-95" viewBox="0 0 36 36">
          <path class="text-white/5" stroke="currentColor" stroke-width="2.5" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
          <path class="text-[#D6B981]" stroke="currentColor" stroke-dasharray="98, 100" stroke-width="2.5" stroke-linecap="round" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
        </svg>
        <span class="absolute text-[6px] font-mono font-bold text-[#F5F5F0]">98</span>
      </div>
      <div class="text-left leading-none">
        <span class="text-[4px] font-mono text-[#737373] uppercase tracking-widest block">Page Speed</span>
        <span class="text-[5px] font-mono text-[#D6B981] uppercase font-bold mt-0.5 block">Performance Score</span>
      </div>
    </div>

  </div>

</div>
