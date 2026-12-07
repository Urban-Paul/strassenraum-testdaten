/* Plan per Drag & Drop laden, nach dem Laden zur Arbeitsfläche springen */
(function(){
const fb=document.getElementById("fb");if(!fb)return;
let dc=0;const isF=e=>e.dataTransfer&&Array.from(e.dataTransfer.types||[]).includes("Files");
window.addEventListener("dragenter",e=>{if(!isF(e))return;dc++;e.preventDefault();document.body.classList.add("dragging")});
window.addEventListener("dragover",e=>{if(isF(e))e.preventDefault()});
window.addEventListener("dragleave",e=>{if(!isF(e))return;if(--dc<=0){dc=0;document.body.classList.remove("dragging")}});
window.addEventListener("drop",e=>{dc=0;document.body.classList.remove("dragging");if(!isF(e))return;e.preventDefault();
  const f=Array.from(e.dataTransfer.files||[]).find(x=>/^image\//.test(x.type));if(!f)return;
  const dt=new DataTransfer();dt.items.add(f);fb.files=dt.files;fb.dispatchEvent(new Event("change",{bubbles:true}))});
fb.addEventListener("change",()=>{const t0=Date.now(),w=document.getElementById("work");
  const go=()=>{if(document.body.dataset.stage!=="0"&&w&&w.offsetParent){if(w.getBoundingClientRect().top>window.innerHeight*.6)w.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"});return}
    if(Date.now()-t0<15000)setTimeout(go,250)};setTimeout(go,300)});
})();
