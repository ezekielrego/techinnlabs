import React from 'react';
import { createRoot } from 'react-dom/client';
import LiquidMilkTypography from './components/LiquidMilkTypography';
function mount(){
 const h=document.querySelector<HTMLElement>('.hero h1');
 if(!h||h.dataset.milkyMounted)return;
 h.dataset.milkyMounted='true';
 h.classList.add('milky-headline');
 h.setAttribute('aria-label','Useful software. Built differently.');
 h.textContent='';
 const frame=document.createElement('div');frame.className='milky-headline-root';h.append(frame);
 createRoot(frame).render(<LiquidMilkTypography ariaLabel="Useful software. Built differently. Techinn Labs"/>);
}
setTimeout(mount,1600);
