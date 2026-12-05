import React from 'react';
import { createRoot } from 'react-dom/client';
import LiquidMilkTypography from './components/LiquidMilkTypography';
function mount(){
 const image=document.querySelector<HTMLImageElement>('.hero img[src*="hero-illustration"]');
 if(!image||document.querySelector('.milky-hero-stage'))return;
 const stage=document.createElement('div');stage.className='milky-hero-stage';
 const light=document.createElement('div');light.className='milk-light-merge';light.setAttribute('aria-hidden','true');
 light.innerHTML=`<svg viewBox="0 0 1024 569" preserveAspectRatio="none"><defs><linearGradient id="milk-beam-flow" x1="277" y1="0" x2="512" y2="520" gradientUnits="userSpaceOnUse"><stop stop-color="#f9f7ff"/><stop offset=".3" stop-color="#8295ff"/><stop offset="1" stop-color="#e9f4ff" stop-opacity=".2"/></linearGradient><filter id="milk-beam-blur"><feGaussianBlur stdDeviation="9"/></filter></defs><path class="milk-stream-halo" d="M277 0 C277 105 240 140 270 225 S365 430 512 520" stroke="url(#milk-beam-flow)" stroke-width="18" filter="url(#milk-beam-blur)" fill="none"/><path class="milk-stream" d="M277 0 C277 105 240 140 270 225 S365 430 512 520" stroke="url(#milk-beam-flow)" stroke-width="2" fill="none"/></svg>`;
 stage.append(light);
 const root=document.createElement('div');root.className='milky-hero-root';stage.append(root);
 image.insertAdjacentElement('afterend',stage);
 const hero=document.querySelector<HTMLElement>('.hero')!;
 const alignCentered=()=>{
  if(!stage.isConnected)return;
  const offset=parseFloat(stage.style.getPropertyValue('--milk-center-x'))||0;
  const bounds=root.getBoundingClientRect();const heroBounds=hero.getBoundingClientRect();
  const originalCenter=bounds.left+bounds.width/2-offset;
  stage.style.setProperty('--milk-center-x',`${heroBounds.left+heroBounds.width/2-50-originalCenter}px`);
  const positioned=root.getBoundingClientRect();
  const beam=getComputedStyle(hero,'::before');
  const beamX=heroBounds.right-parseFloat(beam.left)-parseFloat(beam.width)/2;
  const x=Math.max(0,Math.min(1024,(beamX-positioned.left)/positioned.width*1024));
  const path=`M${x} 0 C${x} 105 ${x-37} 140 ${x-7} 225 S365 430 512 520`;
  light.querySelectorAll('path').forEach(p=>p.setAttribute('d',path));
  light.querySelector('linearGradient')?.setAttribute('x1',String(x));
 };
 alignCentered();
 const layout=new ResizeObserver(alignCentered);layout.observe(stage);
 const resize=()=>requestAnimationFrame(alignCentered);
 window.addEventListener('resize',resize);document.fonts.ready.then(alignCentered);

 createRoot(root).render(<LiquidMilkTypography ariaLabel="Useful software. Built differently. Techinn Labs — interactive milky lettering and light-fed splash pool"/>);
 let impactTimer=0;
 const observer=new IntersectionObserver(([entry])=>stage.dataset.visible=String(entry.isIntersecting));observer.observe(stage);
 const pulse=setInterval(()=>{
  const video=document.querySelector<HTMLVideoElement>('.hero video');
  if(document.hidden||stage.dataset.visible!=='true'||!video||video.paused||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  stage.classList.remove('milk-impact');void stage.offsetWidth;stage.classList.add('milk-impact');
  impactTimer=window.setTimeout(()=>window.dispatchEvent(new Event('techinn:beam-impact')),1000);
 },5000);
 window.addEventListener('pagehide',event=>{if(!event.persisted){clearInterval(pulse);clearTimeout(impactTimer);observer.disconnect();layout.disconnect();window.removeEventListener('resize',resize);}},{once:true});
}
setTimeout(mount,1600);
