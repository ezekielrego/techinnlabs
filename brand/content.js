(() => {
  if(window.__techinnCopyMounted)return;
  window.__techinnCopyMounted=true;
  const labels={Pricing:'Explore Apps',Resources:'Roadmap & Resources',Download:'Videos','Star Us':'GitHub','Sign In':'Contribute','Sign Up':'Support Us'};
  const primaryLinks={'/pricing':'/#apps','/download':'/#videos','/login':'/#community','/signup':'/#support','https://github.com/hcengineering/platform':'https://github.com/ezekielrego'};
  const categories=['Phone Utilities','Automation','Privacy & Security','Developer Tools','AI Experiments','Zimbabwean Solutions'];
  const setText=(node,value)=>{if(node&&node.textContent!==value)node.textContent=value;};
  function update(){
    for(const header of document.querySelectorAll('header,body > nav')){
      const walker=document.createTreeWalker(header,NodeFilter.SHOW_TEXT);
      while(walker.nextNode()){
        const node=walker.currentNode,old=node.nodeValue.trim();
        if(labels[old])node.nodeValue=node.nodeValue.replace(old,labels[old]);
      }
      header.querySelectorAll('a[href]').forEach(a=>{
        const href=a.getAttribute('href');if(primaryLinks[href])a.setAttribute('href',primaryLinks[href]);
        if(a.href==='https://github.com/ezekielrego'){a.target='_blank';a.rel='noopener noreferrer';}
      });
    }
    const hero=document.querySelector('.hero');
    if(!hero)return;
    const headline=hero.querySelector('h1');
    if(!headline?.dataset.milkyMounted)setText(headline,'Useful software. Built differently.');
    setText(hero.querySelector(':scope > .container > p'),'Free applications, clever shortcuts, and experimental tools. Discover what we’re building and help shape what comes next.');
    const cta=hero.querySelector(':scope > .container > div:nth-child(3) a');
    if(cta){cta.setAttribute('href','/#apps');setText(cta.querySelector('span'),'Explore Apps');}
    hero.querySelectorAll('ul').forEach(ul=>Array.from(ul.children).forEach((li,i)=>{if(categories[i])setText(li,categories[i]);}));
    const anchors={'.stay-productive':'apps','.work-together':'videos','.source-of-truth':'roadmap','.knowledge':'documentation'};
    for(const [selector,id] of Object.entries(anchors)){const el=document.querySelector(selector);if(el)el.id=id;}
    const community=document.querySelector('.work-together h2');if(community)community.id='community';
    const sections=document.querySelectorAll('section');if(sections.length)sections[sections.length-1].id='support';
  }
  document.addEventListener('click',event=>{
    const link=event.target.closest('header a,body > nav a,.hero a');
    if(!link)return;
    const url=new URL(link.href,location.href);
    if(url.origin!==location.origin||!url.hash)return;
    const target=document.getElementById(url.hash.slice(1));
    if(!target)return;
    event.preventDefault();event.stopImmediatePropagation();
    document.querySelector('button[aria-label="Close menu"]')?.click();
    target.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
  },true);
  setTimeout(()=>{
    update();
    let queued=false;
    new MutationObserver(()=>{if(!queued){queued=true;requestAnimationFrame(()=>{queued=false;update();});}}).observe(document.body,{childList:true,subtree:true});
  },1300);
})();
