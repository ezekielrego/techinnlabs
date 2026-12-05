import type { BustPointData } from './lib/pointCloud';

async function loadParticles(): Promise<BustPointData> {
  const response=await fetch('/ghost/particles.bin');
  if(!response.ok)throw new Error('Particle data unavailable');
  const buffer=await response.arrayBuffer();
  const header=new DataView(buffer);
  const count=header.getUint32(0,true);
  if(count!==66000 || buffer.byteLength!==12+count*40)throw new Error('Invalid particle data');
  let offset=12;
  const read=(size:number)=>{const a=new Float32Array(buffer,offset,size);offset+=size*4;return a};
  return {count,glintMinX:header.getFloat32(4,true),glintMaxX:header.getFloat32(8,true),positions:read(count*3),normals:read(count*3),parts:read(count),shades:read(count*2),rands:read(count)};
}
import { startStageEngine } from './lib/stageEngine';

async function mount() {
  const experimental=/^\/dev2\/?$/.test(location.pathname);
  const hero = experimental ? document.querySelector<HTMLElement>('main > section:last-child') : document.querySelector<HTMLElement>('.hero');
  if (!hero || hero.querySelector('.ghost-hero')) return;
  const layer = document.createElement('div');
  layer.className = 'ghost-hero';
  layer.setAttribute('aria-hidden', 'true');
  if(experimental){
    const clock=hero.querySelector<HTMLSourceElement>('source[src*="/cta/clock"]')?.parentElement as HTMLVideoElement|null;
    const holder=clock?.parentElement || hero.querySelector<HTMLElement>('.container > div.pointer-events-none');
    if(!holder)return;
    if(clock){clock.pause();clock.style.display='none';}
    holder.classList.add('dev2-clock-holder');
    layer.classList.add('ghost-footer');holder.append(layer);
    hero.querySelectorAll<HTMLImageElement>('img[src*="cta-illustration"]').forEach(img=>img.style.display='none');
  }else hero.append(layer);
  hero.dataset.ghostState = 'loading';
  try {
    const bustData = await loadParticles();
    if (!layer.isConnected) return;
    const stop = startStageEngine({
      container: layer,
      bustData,
      reducedMotion: matchMedia('(prefers-reduced-motion: reduce)').matches,
      onReady: () => { layer.classList.add('ghost-ready'); requestAnimationFrame(() => { hero.dataset.ghostState = 'ready'; }); },
    });
    window.addEventListener('pagehide', event => { if (!event.persisted) stop(); }, {once:true});
  } catch (error) {
    hero.dataset.ghostState = 'failed';
    layer.remove();
    console.warn('Hero character unavailable', error);
  }
}
// Let the existing landing-page components hydrate before mounting the character.
setTimeout(() => {
  if ('requestIdleCallback' in window) window.requestIdleCallback(() => mount(), {timeout:1500});
  else mount();
}, 1800);
