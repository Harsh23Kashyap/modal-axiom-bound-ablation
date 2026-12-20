(function(){const a=document.createElement("link").relList;if(a&&a.supports&&a.supports("modulepreload"))return;for(const t of document.querySelectorAll('link[rel="modulepreload"]'))n(t);new MutationObserver(t=>{for(const r of t)if(r.type==="childList")for(const h of r.addedNodes)h.tagName==="LINK"&&h.rel==="modulepreload"&&n(h)}).observe(document,{childList:!0,subtree:!0});function i(t){const r={};return t.integrity&&(r.integrity=t.integrity),t.referrerPolicy&&(r.referrerPolicy=t.referrerPolicy),t.crossOrigin==="use-credentials"?r.credentials="include":t.crossOrigin==="anonymous"?r.credentials="omit":r.credentials="same-origin",r}function n(t){if(t.ep)return;t.ep=!0;const r=i(t);fetch(t.href,r)}})();async function V(){const s=await fetch(new URL("data.json",document.baseURI),{cache:"no-store"});if(!s.ok)throw new Error(`HTTP ${s.status}`);const a=await s.json();if(a.schema!==1||!Array.isArray(a.claims)||!Array.isArray(a.runs)||!Array.isArray(a.cohort))throw new Error("unexpected data shape");return a}function K(s,a){try{const i=localStorage.getItem(s);if(!i)return a;const n=JSON.parse(i);return typeof n=="object"&&n!==null?{...a,...n}:a}catch{return a}}function W(s,a){try{localStorage.setItem(s,JSON.stringify(a))}catch{}}const v=window.matchMedia("(prefers-reduced-motion: reduce)");class F{constructor(a,i,n,t){this.steps=a,this.intervalMs=i,this.onStep=n,this.onState=t,document.addEventListener("visibilitychange",()=>{document.hidden&&this.pause()})}steps;intervalMs;onStep;onState;timer;step=0;play(){if(v.matches){this.jump(this.steps-1);return}this.timer===void 0&&(this.onState("playing"),this.timer=window.setInterval(()=>{if(this.step>=this.steps-1){this.stop("done");return}this.jump(this.step+1)},this.intervalMs))}pause(){this.timer!==void 0&&this.stop("paused")}reset(){this.stop("paused"),this.jump(0)}jump(a){this.step=Math.max(0,Math.min(a,this.steps-1)),this.onStep(this.step)}stop(a){window.clearInterval(this.timer),this.timer=void 0,this.onState(a)}}function H(s,a,i,n){const t={schema:1,package_version:i.package_version,data_sha256:i.data_sha256,claim_ids:n,exported_at:new Date().toISOString(),...a},r=new Blob([JSON.stringify(t,null,1)],{type:"application/json"}),h=document.createElement("a");h.href=URL.createObjectURL(r),h.download=s,h.click(),URL.revokeObjectURL(h.href)}const u=document.querySelector("#status"),P=document.querySelector("#error"),l=document.querySelector("#app"),I="axiom-bench-prefs",p="K45",x=["treatment","secondary-bound3","control"],N=["control","secondary-bound3","treatment"],d=s=>s.replace(/[&<>"]/g,a=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[a]),g=s=>`bound ${s.bound}, seed ${s.seed}`;function Y(s){const a=e=>s.claims.find(o=>o.id===e),i=e=>{const o=a(e);return`<p class="claim"><span class="claim-text">${d(o.text)}</span> <span class="claim-label">${d(o.id)}, ${d(o.label)}</span></p>`},n=Object.fromEntries(s.runs.map(e=>[e.id,e])),t=K(I,{logic:p,a:"control",b:"treatment"});s.cohort.includes(t.logic)||(t.logic=p),n[t.a]||(t.a="control"),(!n[t.b]||t.b===t.a)&&(t.b=t.a==="treatment"?"control":"treatment");const r=(e,o)=>{const c=e.logics[o],y=c.complete?"proof finished":c.unfinished?"run cut off":"no proof";return`<span class="cell ${c.complete?"is-done":""}" role="img" aria-label="${d(o)}, ${d(g(e))}: ${y}"></span>`},h=["control","secondary-bound3","treatment"].map(e=>{const o=n[e],c=o.logics[p];return`<li><span class="mono">bound ${o.bound}</span> ${r(o,p)} <span>${c.complete?"proof finished":"no proof"}</span></li>`}).join(""),E=e=>e.length?`<ul class="axioms">${e.map(o=>`<li><code>${d(o)}</code></li>`).join("")}</ul>`:'<p class="muted">No axioms saved for this run.</p>',M=s.cohort.map(e=>`<tr><th scope="row" class="mono">${d(e)}</th>${x.map(o=>`<td>${r(n[o],e)}</td>`).join("")}</tr>`).join(""),D=x.map(e=>`<td class="mono">${s.cohort.filter(o=>n[e].logics[o].complete).length} of ${s.cohort.length}</td>`).join(""),C=s.runs.map(e=>`<option value="${e.id}">${d(g(e))}</option>`).join("");l.innerHTML=`
  <header class="hero">
    <div class="hero-text">
      <p class="eyebrow">An independent study of an OOPSLA paper on synthesizing axioms for modal logics</p>
      <h1>Axiom completeness at smaller model bounds</h1>
<details class="study-question"><summary>Read the full question</summary><p>Does the synthesizer still prove its axioms complete when the model size bound drops from four to two?</p></details>
      <h2>What the paper showed, at its default model size bound 4</h2>
      <p>The paper learns modal axioms for classes of frames, such as transitive or Euclidean frames, by testing candidate formulas on finite models up to a size bound. It then tries to prove, automatically, that the learned axioms are complete for the class. Its Table 2 reports most logics proven complete this way at bound 4.</p>
      <h2>Our result, bound 2 against bound 4, seed 0</h2>
      ${i("C1")}
      ${i("C2")}
      <p><button type="button" id="open-saved" class="primary">Inspect ${p} on the logic bench</button></p>
    </div>
    <aside class="sheet saved" aria-labelledby="saved-title">
      <h2 id="saved-title">Saved example: ${p} at bounds 4, 3 and 2, seed 0</h2>
      <ul class="mini-ladder">${h}</ul>
      <h3>Axioms kept at bound 4, seed 0</h3>
      ${E(n.control.logics[p].good_axioms)}
      <h3>Axioms kept at bound 2, seed 0</h3>
      ${E(n.treatment.logics[p].good_axioms)}
    </aside>
  </header>

  <div class="halves">
  <section class="half" id="paper" aria-labelledby="paper-title">
    <h2 id="paper-title">The paper: learning axioms from finite frames</h2>
    <h3>What it set out to do</h3>
    <p>Given a class of frames described in first-order logic, find a short set of modal axioms that holds on exactly that class, without a person writing the axioms by hand.</p>
    <h3>Its method in plain terms</h3>
    <ol class="steps">
      <li>Propose a candidate modal formula from a grammar.</li>
      <li>Ask an SMT solver for a finite frame, up to the model size bound, that separates the candidate from the class. Such a frame is a counterexample and steers the next proposal.</li>
      <li>Keep candidates that survive as GOOD axioms and prune ones implied by the others.</li>
      <li>Try to prove the kept set complete for the class. This proof can finish or not; when it does not, the set may still be complete.</li>
    </ol>
    <h3>What the paper's Table 2 predicts for our cohort, at bound 4</h3>
    <p>The paper's Table 2 predicts that every logic in our cohort except EUCLIDEAN, CONVERGENT and M5 is proven complete at bound 4. Our own count for the same setting sits in the study half under its own heading.</p>
  </section>

  <section class="half" id="study" aria-labelledby="study-title">
    <h2 id="study-title">Our study: the same synthesizer at smaller bounds</h2>
    <h3>Reproduction: our control at bound 4, seed 0, against the paper's Table 2</h3>
    <p>Before the cohort runs, a development slice (REFLEXIVE, SERIAL and TRANSITIVE) ran at the paper's defaults and every logic in it was proven complete.</p>
    ${i("C6")}
    ${i("C10")}
    ${i("C11")}
    <h3>Extension: bound 2 against bound 4, seed 0 (sealed primary test)</h3>
    ${i("C3")}
    ${i("C4")}
    <h3>Secondary arm: bound 3, seed 0</h3>
    ${i("C5")}
    <h3>Seed check: bounds 4 and 2, seed 1</h3>
    ${i("C7")}
    ${i("C8")}
    ${i("C9")}
    <h3>Run conditions on the shared machine, all arms</h3>
    ${i("C12")}
  </section>
  </div>

  <section id="bench" class="bench" aria-labelledby="bench-title">
    <h2 id="bench-title">Logic bench: one cohort logic across five runs</h2>
    <p class="lead">Pick a logic, read what each run kept, compare two runs and download the comparison. Every value comes from the saved run results.</p>
    <div class="bench-grid">
      <div class="logic-list" role="group" aria-label="Cohort logics">
        ${s.cohort.map(e=>`<button type="button" class="logic" data-logic="${d(e)}" aria-pressed="false">${d(e)}</button>`).join("")}
      </div>
      <div class="sheet" id="sheet">
        <h3 id="sheet-title" class="mono"></h3>
        <p id="sheet-paper"></p>
        <div class="scroll-region" role="region" aria-label="Runs for the chosen logic" tabindex="0">
          <table class="runs">
            <caption class="sr">Each run of the chosen logic: setting, proof outcome and axioms kept</caption>
            <thead><tr><th scope="col">Run</th><th scope="col">Completeness proof</th><th scope="col">GOOD axioms kept</th></tr></thead>
            <tbody id="run-rows"></tbody>
          </table>
        </div>
        <div class="compare">
          <label>Run A <select id="run-a">${C}</select></label>
          <label>Run B <select id="run-b">${C}</select></label>
        </div>
        <p id="compare-result" class="compare-result" aria-live="polite"></p>
        <div class="actions">
          <button type="button" id="play">Step through bounds 4, 3, 2 (seed 0)</button>
          <button type="button" id="pause">Pause</button>
          <span id="playstate" class="muted">stopped</span>
          <button type="button" id="export" class="primary">Download this comparison</button>
        </div>
        <p class="muted small">The download is a JSON file with the package version, the data hash and the claim ids. Check it with <code>python3 website/tools/check_export.py &lt;file&gt;</code>.</p>
      </div>
    </div>
  </section>

  <section id="ladder" class="ladder" aria-labelledby="ladder-title">
    <h2 id="ladder-title">Bound ladder: completeness proof per logic at bounds 2, 3 and 4, seed 0</h2>
    <p class="lead">A filled cell means the proof finished in that run; an outlined cell means it did not.</p>
    <div class="scroll-region" role="region" aria-label="Bound ladder table" tabindex="0">
      <table class="ladder-table">
        <caption class="sr">Completeness proof outcome for each cohort logic at bounds 2, 3 and 4 with seed 0</caption>
        <thead><tr><th scope="col">Logic</th>${x.map(e=>`<th scope="col">bound ${n[e].bound}</th>`).join("")}</tr></thead>
        <tbody>${M}</tbody>
        <tfoot><tr><th scope="row">Proof finished</th>${D}</tr></tfoot>
      </table>
    </div>
  </section>

  <section id="more" class="more" aria-labelledby="more-title">
    <h2 id="more-title">Methods, limits, evidence and sources</h2>
    <details id="methods"><summary>Methods and limits</summary>
      <p>Cohort: every logic in the paper's Table 2 except the development slice. Each arm ran the released synthesizer from its Zenodo archive in one locked Python environment, without Docker. Only the model size bound and the seed changed between arms. The decision rule, the target and the precision floor were sealed before any cohort run.</p>
      <p>Limits: one solver version, one completeness timeout, two seeds. A proof that did not finish does not show the axioms are incomplete. Every run shared a heavily loaded machine, and whether load caused any timeout was not measured. Novelty of the question was not searched.</p>
    </details>
    <details><summary>What was replicated, extended and built</summary>
      <p>Replicated: the paper's synthesizer at its default bound on the cohort, compared logic by logic with its Table 2. Extended and measured: the same runs at bounds 2 and 3, and a second seed at bounds 4 and 2. Built: the logic bench above, which reads the saved results and exports a comparison that a bundled checker verifies.</p>
    </details>
    <details><summary>Not run</summary>
      <p>A clean rerun of the bound 2, seed 1 arm, which hit its time cap the first time. A run on an idle machine or with a longer timeout, which would separate machine load from the bound; it was not designed or sealed.</p>
    </details>
    <details><summary>Sources and licenses</summary>
      <p>Paper: Synthesizing Axiomatizations using Logic Learning, OOPSLA 2022. Code: the authors' Zenodo archive, CC BY 4.0 record; the code tree carries no license file, so it is not copied here. Design review method: Unslop by Damir Sokolovsky, CC BY 4.0.</p>
    </details>
  </section>`;const L=[...l.querySelectorAll(".logic")],m=l.querySelector("#run-a"),f=l.querySelector("#run-b"),A=l.querySelector("#run-rows"),O=l.querySelector("#play"),q=l.querySelector("#pause"),R=l.querySelector("#playstate");m.value=t.a,f.value=t.b;const T=(e,o)=>e===o?"same":e?"lost":"gained";function w(){const e=t.logic;L.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.logic===e))),l.querySelector("#sheet-title").textContent=e,l.querySelector("#sheet-paper").textContent=`Paper's Table 2 at bound 4: ${s.paper_complete_bound4[e]?"proven complete":"not proven complete"}.`,A.innerHTML=s.runs.map(b=>{const $=b.logics[e],G=$.complete?"finished":$.unfinished?"run cut off at the time cap":"did not finish";return`<tr data-run="${b.id}"><th scope="row">${d(g(b))}</th><td>${r(b,e)} ${G}</td><td>${$.good_axioms.length?$.good_axioms.map(J=>`<code>${d(J)}</code>`).join("<br>"):"none saved"}</td></tr>`}).join("");const o=n[m.value],c=n[f.value],y=o.logics[e].complete,_=c.logics[e].complete,U={same:"no change",lost:"lost from A to B",gained:"gained from A to B"}[T(y,_)];l.querySelector("#compare-result").textContent=`${e}: ${y?"proof finished":"no proof"} at ${g(o)}; ${_?"proof finished":"no proof"} at ${g(c)}. Result: ${U}.`,W(I,t)}L.forEach(e=>e.addEventListener("click",()=>{t.logic=e.dataset.logic,w()}));const j=e=>()=>{const[o,c]=e==="a"?[m,f]:[f,m];o.value===c.value&&(c.value=s.runs.find(y=>y.id!==o.value).id),t.a=m.value,t.b=f.value,w()};m.addEventListener("change",j("a")),f.addEventListener("change",j("b"));const z=e=>A.querySelectorAll("tr").forEach(o=>o.classList.toggle("is-step",o.getAttribute("data-run")===N[e])),S=new F(N.length,900,z,e=>{R.textContent=e});O.addEventListener("click",()=>{S.reset(),S.play()}),q.addEventListener("click",()=>S.pause());const k=()=>{O.hidden=v.matches,q.hidden=v.matches,R.hidden=v.matches};v.addEventListener("change",k),k(),l.querySelector("#open-saved").addEventListener("click",()=>{t.logic=p,w(),l.querySelector("#bench").scrollIntoView(),l.querySelector(`.logic[data-logic="${p}"]`).focus()}),l.querySelector("#export").addEventListener("click",()=>{const e=t.logic,o=[n[m.value],n[f.value]].map(c=>({id:c.id,bound:c.bound,seed:c.seed,...c.logics[e]}));H(`axiom-compare-${e}-${o[0].id}-vs-${o[1].id}.json`,{logic:e,runs:o,change:T(o[0].complete,o[1].complete),paper_complete_bound4:s.paper_complete_bound4[e]},s,["C1","C2","C5","C7","C9"])}),w()}async function B(){u.hidden=!1,u.setAttribute("aria-busy","true"),u.textContent="Loading saved results",P.hidden=!0;try{const s=await V();Y(s),l.hidden=!1,l.setAttribute("data-ready",""),u.setAttribute("aria-busy","false"),u.textContent="Saved results loaded",u.hidden=!0}catch{u.setAttribute("aria-busy","false"),u.textContent="",P.hidden=!1}}document.querySelector("#retry").addEventListener("click",()=>{B()});B();
