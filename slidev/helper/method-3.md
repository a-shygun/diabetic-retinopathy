---
layout: default
---

<div class="slide-frame fusion-article-slide">
  <img class="fusion-article-image" src="/images/fusionnet-article-screenshot.png" alt="Scientific Reports article page for AI driven Hybrid CNN transformer model for early detection and severity assessment of diabetic retinopathy, published 28 May 2026" />
</div>
<div class="deck-footer"><span>METHOD 3 / FUSIONNET</span><span>21 / 29</span></div>

<style>

:global(.fusion-architecture-flow) { display:grid; flex:1; min-height:0; grid-template-columns:1fr 36px 1.55fr 44px 1.25fr 36px .95fr; align-items:center; gap:8px; }
:global(.fusion-architecture-node) { min-width:0; border:2px solid var(--line); border-radius:14px; padding:18px 10px; text-align:center; color:var(--ink); font-size:16px; line-height:1.25; }
:global(.fusion-architecture-node small) { display:block; margin-top:7px; color:var(--muted); font-size:13px; line-height:1.4; }
:global(.fusion-architecture-branches) { display:flex; flex-direction:column; gap:18px; }
:global(.fusion-architecture-cnn) { border-color:#d97732; background:#fff7f0; }
:global(.fusion-architecture-transformer) { border-color:#087f82; background:#eef9f8; }
:global(.fusion-architecture-fusion) { border-color:#647fbd; background:#f3f6ff; }
:global(.fusion-architecture-output) { border-color:var(--ink); background:#eef4f7; }
:global(.fusion-architecture-arrow), :global(.fusion-architecture-merge-arrows) { color:#647f80; font-size:30px; font-weight:700; line-height:1; text-align:center; }
:global(.fusion-architecture-merge-arrows) { display:grid; align-self:stretch; grid-template-rows:1fr 1fr; align-items:center; }
:global(.fusion-context-layout) { display:grid; flex:1; min-height:0; grid-template-columns:1.15fr .85fr; align-items:center; gap:32px; }
:global(.fusion-context-flow) { display:flex; flex-direction:column; align-items:center; gap:5px; }
:global(.fusion-flow-node) { width:100%; border:1px solid var(--line); padding:7px 10px; text-align:center; font-size:13px; font-weight:700; }
:global(.fusion-flow-node small) { display:block; color:var(--muted); font-size:11px; font-weight:400; }
:global(.fusion-flow-branches) { display:grid; width:100%; grid-template-columns:1fr 1fr; gap:10px; }
:global(.fusion-flow-branch:first-child) { border-top:2px solid #d97732; }
:global(.fusion-flow-branch:last-child) { border-top:2px solid var(--accent); }
:global(.fusion-flow-arrow) { color:var(--accent); font-size:18px; line-height:1; }
:global(.fusion-flow-fusion) { border-color:var(--accent); }
:global(.fusion-flow-output) { background:#f3f6f8; }
:global(.fusion-approaches) { display:flex; flex-direction:column; gap:20px; }
:global(.fusion-approaches section) { border-top:1px solid var(--line); padding-top:10px; }
:global(.fusion-approaches h2) { margin:0 0 8px; font-size:17px; }
:global(.fusion-approaches ul) { margin:0; padding-left:20px; }
:global(.fusion-article-slide) { display:flex; align-items:center; justify-content:center; }
:global(.fusion-article-image) { display:block; width:100%; height:100%; object-fit:contain; }
:global(.split-numbers) { display:flex; flex-direction:column; gap:8px; font-size:24px; }
:global(.fusion-dataset-layout) { grid-template-columns:1.15fr .85fr; gap:24px; }


:global(.fusion-class-table) { width:100%; table-layout:fixed; font-size:12px; }
:global(.fusion-class-table th), :global(.fusion-class-table td) { padding:7px 5px; }
:global(.fusion-class-table th:first-child), :global(.fusion-class-table td:first-child) { width:8%; font-weight:700; }
:global(.fusion-class-table th:nth-child(2)), :global(.fusion-class-table td:nth-child(2)) { width:28%; text-align:left; }
:global(.fusion-class-table th:nth-child(n+3)), :global(.fusion-class-table td:nth-child(n+3)) { text-align:right; }
:global(.fusion-class-table .total-row th), :global(.fusion-class-table .total-row td) { border-top:2px solid var(--ink); font-weight:700; }
:global(.fusion-class-caption) { margin-top:8px !important; color:var(--muted) !important; font-size:11px; }
:global(.fusion-dataset-note) { display:grid; grid-template-columns:1fr 1fr; align-content:center; gap:16px 22px; }
:global(.fusion-dataset-note section) { border-top:1px solid var(--line); padding-top:8px; }
:global(.fusion-dataset-note h2) { margin:0 0 6px; font-size:14px; }
:global(.fusion-dataset-note p) { margin:0; color:var(--muted); font-size:12px; line-height:1.45; }
:global(.fusion-metrics) { grid-template-columns:repeat(4,1fr); gap:24px; margin:20px 3% 16px; }
:global(.fusion-metrics .metric-value) { font-size:40px; }

:global(.fusion-result-details) { display:grid; grid-template-columns:1fr 1fr; gap:32px; margin:8px 3% 16px; }
:global(.fusion-result-details section) { border-top:1px solid var(--line); padding-top:9px; }
:global(.fusion-result-details h2) { margin:0 0 6px; font-size:15px; }
:global(.fusion-result-details p) { margin:0; color:var(--muted); font-size:13px; line-height:1.5; }
:global(.fusion-results-split) { grid-template-columns:1fr 1.05fr; gap:20px; align-items:center; }

:global(.fusion-cm-table) { width:100%; table-layout:fixed; border-collapse:collapse; font-size:11px; }
:global(.fusion-cm-table caption) { padding:0 0 7px; color:var(--muted); font-size:11px; text-align:left; }
:global(.fusion-cm-table th), :global(.fusion-cm-table td) { padding:7px 4px; text-align:center; }
:global(.fusion-cm-table thead th) { font-size:10px; }
:global(.fusion-cm-table th:first-child) { width:24%; text-align:left; }
:global(.fusion-cm-cell) { height:42px; border:2px solid #fff; font-size:14px; font-weight:700; }
:global(.fusion-cm-diagonal) { box-shadow:inset 0 0 0 2px #087f82; }
:global(.cm-heat-0) { background:#f3f6f8; }
:global(.cm-heat-1) { background:#dceef6; }
:global(.cm-heat-2) { background:#badcea; }
:global(.cm-heat-3) { background:#80b8d1; }
:global(.cm-heat-4) { background:#4d8faf; color:#fff; }
:global(.cm-heat-5) { background:#245d7a; color:#fff; }
:global(.fusion-roc-figure img), :global(.fusion-cm-figure img) { width:100%; height:275px; object-fit:contain; }
:global(.result-note-row) { display:flex; justify-content:space-between; gap:24px; border-top:1px solid var(--line); padding-top:10px; color:var(--muted); font-size:12px; }
</style>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>FusionNet joins local features with global context</h1>
    <p class="lede">The paper recalibrates two feature streams before combining them.</p>
  </div>
  <div class="fusion-context-layout">
    <div class="fusion-context-flow">
      <div class="fusion-flow-node">Preprocessed retinal image</div>
      <div class="fusion-flow-arrow" v-click.fade-in.up="1">↓</div>
      <div class="fusion-flow-branches">
        <div class="fusion-flow-node fusion-flow-branch" v-click.fade-in.up="1">CNN · GoogLeNet<small>Local features · 1,024 values</small></div>
        <div class="fusion-flow-node fusion-flow-branch" v-click.fade-in.up="1">Attention · Vision Transformer<small>Global context · 768 values</small></div>
      </div>
      <div class="fusion-flow-arrow" v-click.fade-in.up="2">↓</div>
      <div class="fusion-flow-node fusion-flow-fusion" v-click.fade-in.up="2">Cross-attention + concatenation<small>1,792-value fused representation</small></div>
      <div class="fusion-flow-arrow" v-click.fade-in.up="3">↓</div>
      <div class="fusion-flow-node fusion-flow-output" v-click.fade-in.up="3">DR severity grade · 0 to 4</div>
    </div>
    <div class="fusion-approaches">
      <section>
        <h2>CNN-based approaches</h2>
        <ul>
          <li>Strong local feature extraction</li>
          <li>Fine-grained lesion detection</li>
          <li>Weak global contextual modeling</li>
        </ul>
      </section>
      <section>
        <h2>Transformer-based approaches</h2>
        <ul>
          <li>Global feature modeling</li>
          <li>Self-attention mechanisms</li>
          <li>Reduced sensitivity to subtle, localized lesions</li>
        </ul>
      </section>
    </div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 3 / FUSIONNET</span><span>22 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>The study links two feature streams to one grading head</h1>
    <p class="lede">Hybrid CNN–Transformer architecture: GoogLeNet + Vision Transformer</p>
  </div>
  <div class="fusion-architecture-flow">
    <div class="fusion-architecture-node fusion-architecture-input">Preprocessed retinal image</div>
    <div class="fusion-architecture-arrow">→</div>
    <div class="fusion-architecture-branches">
      <div class="fusion-architecture-node fusion-architecture-cnn"><b>CNN branch · GoogLeNet</b><small>Local features<br>Local feature vector: 1,024 dimensions</small></div>
      <div class="fusion-architecture-node fusion-architecture-transformer"><b>ViT branch</b><small>Global context<br>Global feature vector: 768 dimensions</small></div>
    </div>
    <div class="fusion-architecture-merge-arrows"><span>↘</span><span>↗</span></div>
    <div class="fusion-architecture-node fusion-architecture-fusion"><b>Feature fusion</b><small>Cross-attention + concatenation<br>Concatenated representation:<br>1,792 dimensions</small></div>
    <div class="fusion-architecture-arrow">→</div>
    <div class="fusion-architecture-node fusion-architecture-output"><b>DR severity</b><small>Grade 0–4</small></div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 3 / FUSIONNET</span><span>23 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>The paper reports a 4,855-image split</h1>
    <p class="lede">Its class table allocates images across training, validation, and test sets.</p>
  </div>
  <div class="dataset-layout fusion-dataset-layout">
    <div class="fusion-class-table-panel">
      <table class="data-table fusion-class-table">
        <thead><tr><th>Class</th><th>Severity</th><th>Train</th><th>Validation</th><th>Test</th><th>Total</th></tr></thead>
        <tbody>
          <tr><td>0</td><td>No DR</td><td>1,805</td><td>226</td><td>160</td><td>2,191</td></tr>
          <tr><td>1</td><td>Mild</td><td>370</td><td>46</td><td>33</td><td>449</td></tr>
          <tr><td>2</td><td>Moderate</td><td>999</td><td>125</td><td>88</td><td>1,212</td></tr>
          <tr><td>3</td><td>Severe</td><td>193</td><td>24</td><td>18</td><td>235</td></tr>
          <tr><td>4</td><td>Proliferative</td><td>633</td><td>79</td><td>56</td><td>768</td></tr>
          <tr class="total-row"><th colspan="2">Total</th><td>4,000</td><td>500</td><td>355</td><td>4,855</td></tr>
        </tbody>
      </table>
      <p class="fusion-class-caption">Class-wise image counts across the dataset splits.</p>
    </div>
    <div class="dataset-note fusion-dataset-note">
      <section>
        <h2>Training and validation</h2>
        <p>APTOS 2019<br>Messidor-2</p>
      </section>
      <section>
        <h2>Independent evaluation</h2>
        <p>Three additional unseen datasets</p>
      </section>
      <section>
        <h2>Dataset split</h2>
        <p>Stratified sampling<br>Class-wise counts shown in the table</p>
      </section>
      <section>
        <h2>Image preparation</h2>
        <p>RGB / grayscale input<br>Resizing: 224 × 224<br>Gaussian smoothing: 3 × 3 kernel, σ = 0.5<br>Pixel normalization</p>
      </section>
    </div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 3 / FUSIONNET</span><span>24 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>FusionNet reports high accuracy with 42 ms inference</h1>
    <p class="lede">These results belong to the paper’s experimental setup.</p>
  </div>
  <div class="metric-row fusion-metrics">
    <div class="metric"><div class="metric-value">98.85<span>%</span></div><div class="metric-label">accuracy</div></div>
    <div class="metric"><div class="metric-value">0.981</div><div class="metric-label">ROC AUC</div></div>
    <div class="metric"><div class="metric-value">97.62<span>%</span></div><div class="metric-label">weighted F1 score</div></div>
    <div class="metric"><div class="metric-value">42<span>ms</span></div><div class="metric-label">per image</div></div>
  </div>
  <div class="fusion-result-details">
    <section>
      <h2>Model characteristics</h2>
      <p>GoogLeNet: 22 layers<br>ViT: 12-layer structure<br>Total parameters: 8.3 million</p>
    </section>
    <section>
      <h2>Training configuration</h2>
      <p>Epochs: 30<br>Early stopping: 5</p>
    </section>
  </div>
  <div class="result-note-row"><span>Inference hardware: NVIDIA RTX 3080</span><span>Weighted F1 score as reported in the abstract</span></div>
</div>
<div class="deck-footer"><span>METHOD 3 / FUSIONNET RESULTS</span><span>25 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>Class-level errors remain visible in the paper figures</h1>
    <p class="lede">The ROC curves and confusion matrix show performance across five grades.</p>
  </div>
  <div class="split-layout fusion-results-split">
    <figure class="figure fusion-roc-figure"><img src="/images/fusionnet-roc.png" alt="Class-specific ROC curves for FusionNet diabetic retinopathy detection" /><figcaption>Class-specific ROC curves.</figcaption></figure>
    <figure class="figure fusion-cm-figure">
      <table class="data-table fusion-cm-table" aria-label="FusionNet five-grade confusion matrix. Rows are true grades and columns are predicted grades.">
        <caption>Rows: true grade · Columns: predicted grade</caption>
        <thead><tr><th scope="col">True grade</th><th scope="col">Mild</th><th scope="col">Moderate</th><th scope="col">No DR</th><th scope="col">Prolif.</th><th scope="col">Severe</th></tr></thead>
        <tbody>
          <tr><th scope="row">Mild</th><td class="fusion-cm-cell cm-heat-3 fusion-cm-diagonal">85</td><td class="fusion-cm-cell cm-heat-1">20</td><td class="fusion-cm-cell cm-heat-1">10</td><td class="fusion-cm-cell cm-heat-0">0</td><td class="fusion-cm-cell cm-heat-0">0</td></tr>
          <tr><th scope="row">Moderate</th><td class="fusion-cm-cell cm-heat-2">28</td><td class="fusion-cm-cell cm-heat-4 fusion-cm-diagonal">150</td><td class="fusion-cm-cell cm-heat-1">10</td><td class="fusion-cm-cell cm-heat-1">10</td><td class="fusion-cm-cell cm-heat-1">10</td></tr>
          <tr><th scope="row">No DR</th><td class="fusion-cm-cell cm-heat-1">10</td><td class="fusion-cm-cell cm-heat-1">8</td><td class="fusion-cm-cell cm-heat-5 fusion-cm-diagonal">351</td><td class="fusion-cm-cell cm-heat-0">0</td><td class="fusion-cm-cell cm-heat-0">0</td></tr>
          <tr><th scope="row">Proliferative</th><td class="fusion-cm-cell cm-heat-1">6</td><td class="fusion-cm-cell cm-heat-1">4</td><td class="fusion-cm-cell cm-heat-0">0</td><td class="fusion-cm-cell cm-heat-3 fusion-cm-diagonal">85</td><td class="fusion-cm-cell cm-heat-1">6</td></tr>
          <tr><th scope="row">Severe</th><td class="fusion-cm-cell cm-heat-0">0</td><td class="fusion-cm-cell cm-heat-2">30</td><td class="fusion-cm-cell cm-heat-0">0</td><td class="fusion-cm-cell cm-heat-1">16</td><td class="fusion-cm-cell cm-heat-3 fusion-cm-diagonal">85</td></tr>
        </tbody>
      </table>
      <figcaption>Five-grade confusion matrix counts.</figcaption>
    </figure>
  </div>
</div>
<div class="deck-footer"><span>METHOD 3 / FUSIONNET RESULTS</span><span>26 / 29</span></div>
