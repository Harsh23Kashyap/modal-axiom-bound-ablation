import "./base.css";
import "./site.css";
import { loadData, type StudyData, type Run } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";

const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;

const PREFS_KEY = "axiom-bench-prefs";
const SAVED_LOGIC = "K45";
const LADDER_RUNS = ["treatment", "secondary-bound3", "control"];
const STEP_RUNS = ["control", "secondary-bound3", "treatment"];

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
const runName = (r: Run) => `bound ${r.bound}, seed ${r.seed}`;

function render(data: StudyData): void {
  const claim = (id: string) => data.claims.find((c) => c.id === id)!;
  const claimP = (id: string) => {
    const c = claim(id);
    return `<p class="claim"><span class="claim-text">${esc(c.text)}</span> <span class="claim-label">${esc(c.id)}, ${esc(c.label)}</span></p>`;
  };
  const runs = Object.fromEntries(data.runs.map((r) => [r.id, r]));
  const prefs = readPrefs(PREFS_KEY, { logic: SAVED_LOGIC, a: "control", b: "treatment" });
  if (!data.cohort.includes(prefs.logic)) prefs.logic = SAVED_LOGIC;
  if (!runs[prefs.a]) prefs.a = "control";
  if (!runs[prefs.b] || prefs.b === prefs.a) prefs.b = prefs.a === "treatment" ? "control" : "treatment";

  const cell = (r: Run, logic: string) => {
    const rec = r.logics[logic];
    const word = rec.complete ? "proof finished" : rec.unfinished ? "run cut off" : "no proof";
    return `<span class="cell ${rec.complete ? "is-done" : ""}" role="img" aria-label="${esc(logic)}, ${esc(runName(r))}: ${word}"></span>`;
  };
  const saved = (["control", "secondary-bound3", "treatment"] as const).map((id) => {
    const r = runs[id];
    const rec = r.logics[SAVED_LOGIC];
    return `<li><span class="mono">bound ${r.bound}</span> ${cell(r, SAVED_LOGIC)} <span>${rec.complete ? "proof finished" : "no proof"}</span></li>`;
  }).join("");
  const axioms = (list: string[]) => list.length ? `<ul class="axioms">${list.map((a) => `<li><code>${esc(a)}</code></li>`).join("")}</ul>` : `<p class="muted">No axioms saved for this run.</p>`;

  const ladderRows = data.cohort.map((logic) => `<tr><th scope="row" class="mono">${esc(logic)}</th>${LADDER_RUNS.map((id) => `<td>${cell(runs[id], logic)}</td>`).join("")}</tr>`).join("");
  const totals = LADDER_RUNS.map((id) => `<td class="mono">${data.cohort.filter((l) => runs[id].logics[l].complete).length} of ${data.cohort.length}</td>`).join("");
  const options = data.runs.map((r) => `<option value="${r.id}">${esc(runName(r))}</option>`).join("");

  app.innerHTML = `
  <header class="hero">
    <div class="hero-text">
      <p class="eyebrow">An independent study of an OOPSLA paper on synthesizing axioms for modal logics</p>
      <h1>Axiom completeness at smaller model bounds</h1>
<details class="study-question"><summary>Read the full question</summary><p>Does the synthesizer still prove its axioms complete when the model size bound drops from four to two?</p></details>
      <h2>What the paper showed, at its default model size bound 4</h2>
      <p>The paper learns modal axioms for classes of frames, such as transitive or Euclidean frames, by testing candidate formulas on finite models up to a size bound. It then tries to prove, automatically, that the learned axioms are complete for the class. Its Table 2 reports most logics proven complete this way at bound 4.</p>
      <h2>Our result, bound 2 against bound 4, seed 0</h2>
      ${claimP("C1")}
      ${claimP("C2")}
      <p><button type="button" id="open-saved" class="primary">Inspect ${SAVED_LOGIC} on the logic bench</button></p>
    </div>
    <aside class="sheet saved" aria-labelledby="saved-title">
      <h2 id="saved-title">Saved example: ${SAVED_LOGIC} at bounds 4, 3 and 2, seed 0</h2>
      <ul class="mini-ladder">${saved}</ul>
      <h3>Axioms kept at bound 4, seed 0</h3>
      ${axioms(runs.control.logics[SAVED_LOGIC].good_axioms)}
      <h3>Axioms kept at bound 2, seed 0</h3>
      ${axioms(runs.treatment.logics[SAVED_LOGIC].good_axioms)}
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
    ${claimP("C6")}
    ${claimP("C10")}
    ${claimP("C11")}
    <h3>Extension: bound 2 against bound 4, seed 0 (sealed primary test)</h3>
    ${claimP("C3")}
    ${claimP("C4")}
    <h3>Secondary arm: bound 3, seed 0</h3>
    ${claimP("C5")}
    <h3>Seed check: bounds 4 and 2, seed 1</h3>
    ${claimP("C7")}
    ${claimP("C8")}
    ${claimP("C9")}
    <h3>Run conditions on the shared machine, all arms</h3>
    ${claimP("C12")}
  </section>
  </div>

  <section id="bench" class="bench" aria-labelledby="bench-title">
    <h2 id="bench-title">Logic bench: one cohort logic across five runs</h2>
    <p class="lead">Pick a logic, read what each run kept, compare two runs and download the comparison. Every value comes from the saved run results.</p>
    <div class="bench-grid">
      <div class="logic-list" role="group" aria-label="Cohort logics">
        ${data.cohort.map((l) => `<button type="button" class="logic" data-logic="${esc(l)}" aria-pressed="false">${esc(l)}</button>`).join("")}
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
          <label>Run A <select id="run-a">${options}</select></label>
          <label>Run B <select id="run-b">${options}</select></label>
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
        <thead><tr><th scope="col">Logic</th>${LADDER_RUNS.map((id) => `<th scope="col">bound ${runs[id].bound}</th>`).join("")}</tr></thead>
        <tbody>${ladderRows}</tbody>
        <tfoot><tr><th scope="row">Proof finished</th>${totals}</tr></tfoot>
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
  </section>`;

  const listButtons = [...app.querySelectorAll<HTMLButtonElement>(".logic")];
  const selA = app.querySelector<HTMLSelectElement>("#run-a")!;
  const selB = app.querySelector<HTMLSelectElement>("#run-b")!;
  const rows = app.querySelector<HTMLElement>("#run-rows")!;
  const playBtn = app.querySelector<HTMLButtonElement>("#play")!;
  const pauseBtn = app.querySelector<HTMLButtonElement>("#pause")!;
  const playstate = app.querySelector<HTMLElement>("#playstate")!;
  selA.value = prefs.a;
  selB.value = prefs.b;

  const change = (a: boolean, b: boolean) => (a === b ? "same" : a ? "lost" : "gained");

  function showLogic(): void {
    const logic = prefs.logic;
    listButtons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.logic === logic)));
    app.querySelector("#sheet-title")!.textContent = logic;
    app.querySelector("#sheet-paper")!.textContent = `Paper's Table 2 at bound 4: ${data.paper_complete_bound4[logic] ? "proven complete" : "not proven complete"}.`;
    rows.innerHTML = data.runs.map((r) => {
      const rec = r.logics[logic];
      const outcome = rec.complete ? "finished" : rec.unfinished ? "run cut off at the time cap" : "did not finish";
      return `<tr data-run="${r.id}"><th scope="row">${esc(runName(r))}</th><td>${cell(r, logic)} ${outcome}</td><td>${rec.good_axioms.length ? rec.good_axioms.map((a) => `<code>${esc(a)}</code>`).join("<br>") : "none saved"}</td></tr>`;
    }).join("");
    const a = runs[selA.value], b = runs[selB.value];
    const ca = a.logics[logic].complete, cb = b.logics[logic].complete;
    const verdict = { same: "no change", lost: "lost from A to B", gained: "gained from A to B" }[change(ca, cb)];
    app.querySelector("#compare-result")!.textContent = `${logic}: ${ca ? "proof finished" : "no proof"} at ${runName(a)}; ${cb ? "proof finished" : "no proof"} at ${runName(b)}. Result: ${verdict}.`;
    writePrefs(PREFS_KEY, prefs);
  }

  listButtons.forEach((b) => b.addEventListener("click", () => { prefs.logic = b.dataset.logic!; showLogic(); }));
  const onSelect = (which: "a" | "b") => () => {
    const [mine, other] = which === "a" ? [selA, selB] : [selB, selA];
    if (mine.value === other.value) other.value = data.runs.find((r) => r.id !== mine.value)!.id;
    prefs.a = selA.value; prefs.b = selB.value;
    showLogic();
  };
  selA.addEventListener("change", onSelect("a"));
  selB.addEventListener("change", onSelect("b"));

  const highlight = (i: number) => rows.querySelectorAll("tr").forEach((tr) => tr.classList.toggle("is-step", tr.getAttribute("data-run") === STEP_RUNS[i]));
  const playback = new Playback(STEP_RUNS.length, 900, highlight, (s) => { playstate.textContent = s; });
  playBtn.addEventListener("click", () => { playback.reset(); playback.play(); });
  pauseBtn.addEventListener("click", () => playback.pause());
  const applyMotion = () => { playBtn.hidden = reducedMotion.matches; pauseBtn.hidden = reducedMotion.matches; playstate.hidden = reducedMotion.matches; };
  reducedMotion.addEventListener("change", applyMotion);
  applyMotion();

  app.querySelector("#open-saved")!.addEventListener("click", () => {
    prefs.logic = SAVED_LOGIC;
    showLogic();
    app.querySelector("#bench")!.scrollIntoView();
    app.querySelector<HTMLButtonElement>(`.logic[data-logic="${SAVED_LOGIC}"]`)!.focus();
  });

  app.querySelector("#export")!.addEventListener("click", () => {
    const logic = prefs.logic;
    const sides = [runs[selA.value], runs[selB.value]].map((r) => ({ id: r.id, bound: r.bound, seed: r.seed, ...r.logics[logic] }));
    downloadJson(`axiom-compare-${logic}-${sides[0].id}-vs-${sides[1].id}.json`, {
      logic,
      runs: sides,
      change: change(sides[0].complete, sides[1].complete),
      paper_complete_bound4: data.paper_complete_bound4[logic],
    }, data, ["C1", "C2", "C5", "C7", "C9"]);
  });

  showLogic();
}

async function start(): Promise<void> {
  status.hidden = false;
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const data = await loadData();
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
