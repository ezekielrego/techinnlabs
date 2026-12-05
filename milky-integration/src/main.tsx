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
 const button=document.querySelector<HTMLElement>('.hero > .container > div:nth-child(3) a');
 const alignBelowButton=()=>{
  if(!button||!stage.isConnected)return;
  const offset=parseFloat(stage.style.getPropertyValue('--milk-offset'))||0;
  const originalTop=stage.getBoundingClientRect().top-offset;
  stage.style.setProperty('--milk-offset',`${button.getBoundingClientRect().bottom+24-originalTop}px`);
 };
 alignBelowButton();
 const layout=new ResizeObserver(alignBelowButton);layout.observe(stage);if(button)layout.observe(button);
 const resize=()=>requestAnimationFrame(alignBelowButton);
 window.addEventListener('resize',resize);document.fonts.ready.then(alignBelowButton);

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
