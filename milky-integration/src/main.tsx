import React from 'react';
import { createRoot } from 'react-dom/client';
import LiquidMilkTypography from './components/LiquidMilkTypography';
function mount(){
 const list=document.querySelector<HTMLElement>('.stay-productive > .container > ul');
 if(!list||list.querySelector('.milky-feature'))return;
 const feature=document.createElement('li');feature.className='milky-feature';
 const frame=document.createElement('div');frame.className='milky-feature-root';feature.append(frame);
 list.append(feature);
 createRoot(frame).render(<LiquidMilkTypography ariaLabel="Useful software. Built differently. Techinn Labs — interactive milky lettering"/>);
}
setTimeout(mount,1600);
