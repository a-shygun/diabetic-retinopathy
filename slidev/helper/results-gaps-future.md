---
layout: default
---

<div class="slide-frame">
  <div class="slide-heading">
    <h1>Each approach leaves a different validation question</h1>
    <p class="lede">Reported metrics are not directly comparable across different datasets and splits.</p>
  </div>
  <div class="limits-table">
    <div class="limits-row limits-head"><span>Approach</span><span>What the study reports</span><span>Numerical results</span><span>What still needs testing</span></div>
    <div class="limits-row"><b>RSG-Net / CNN</b><span>Messidor-1 test results for 4-grade and binary classification</span><span>4-grade accuracy: 99.36%<br>Binary accuracy: 99.37%</span><span>Performance across independent datasets and devices</span></div>
    <div class="limits-row"><b>Swin Transformer</b><span>Class-level results on IDRiD and APTOS after preprocessing</span><span>IDRiD P/R/F1: 0.96 / 0.96 / 0.96<br>APTOS P/R/F1: 0.86 / 0.80 / 0.83</span><span>Class balance, image quality, and preprocessing dependence</span></div>
    <div class="limits-row"><b>FusionNet</b><span>Aggregate scores and inference measured on NVIDIA RTX 3080</span><span>Accuracy: 98.85%<br>ROC AUC: 0.981<br>Weighted F1: 97.62%<br>42 ms/image</span><span>Class-level errors and performance on lower-cost hardware</span></div>
  </div>
</div>
<div class="deck-footer"><span>COMPARISON</span><span>27 / 29</span></div>

<style>
:global(.limits-table) { margin-top:8px; }
:global(.limits-row) { display:grid; grid-template-columns:.78fr 1.05fr 1.2fr 1.1fr; gap:12px; border-bottom:1px solid var(--line); padding:12px 8px; font-size:12px; line-height:1.4; }
:global(.limits-head) { border-bottom:2px solid var(--ink); font-size:10px; font-weight:700; text-transform:uppercase; }

:global(.shortcomings-layout) { display:grid; flex:1; min-height:0; grid-template-columns:1.05fr .95fr; align-items:center; gap:24px; }
:global(.shortcomings-figure img) { width:100%; max-height:410px; object-fit:contain; }
:global(.shortcomings-figure figcaption) { margin-top:5px; font-size:11px; text-align:center; }
:global(.shortcomings-list) { display:flex; flex-direction:column; gap:12px; }
:global(.shortcomings-list section) { border-top:1px solid var(--line); padding-top:7px; }
:global(.shortcomings-list h2) { margin:0 0 5px; font-size:15px; }
:global(.shortcomings-list ul) { margin:0; padding-left:18px; font-size:12px; line-height:1.35; }
:global(.roadmap), :global(.takeaway-grid) { display:grid; flex:1; grid-template-columns:repeat(3,1fr); align-items:start; gap:28px; margin-top:28px; }
:global(.roadmap > div), :global(.takeaway-grid > div) { border-top:1px solid var(--line); padding-top:12px; }
:global(.roadmap span) { display:block; margin-bottom:14px; color:var(--accent); font-size:12px; font-weight:700; }
:global(.roadmap h2) { margin-bottom:8px; }
:global(.takeaway-grid span) { color:var(--accent); font-size:11px; font-weight:700; }
:global(.close-slide) { justify-content:center; }
:global(.close-slide h1) { max-width:780px; font-size:40px; }
:global(.closing-line) { margin-top:28px !important; font-weight:600; }
</style>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>Each approach has distinct limitations</h1>
    <p class="lede">Generalization, robustness, and deployment still need attention.</p>
  </div>
  <div class="shortcomings-layout">
    <figure class="figure shortcomings-figure">
      <img src="/images/model-generalization-comparison.png" alt="Illustration comparing models evaluated on separate datasets with direct multi-model comparison on a shared dataset" />
      <figcaption>Separate-dataset results can differ from direct comparison on shared data.</figcaption>
    </figure>
    <div class="shortcomings-list">
      <section>
        <h2>RSG-Net — CNN-based</h2>
        <ul>
          <li>Potential overfitting; high training accuracy</li>
          <li>Evaluated only on Messidor-1</li>
          <li>Limited cross-dataset validation</li>
        </ul>
      </section>
      <section>
        <h2>Swin Transformer — Transformer-based</h2>
        <ul>
          <li>Robustness to class imbalance and image-quality variation is unclear</li>
          <li>Recall for mild and severe DR: 0.68</li>
          <li>Depends on cropping, CLAHE, and augmentation</li>
        </ul>
      </section>
      <section>
        <h2>FusionNet — Hybrid CNN–Transformer</h2>
        <ul>
          <li>Confusion between adjacent severity levels</li>
          <li>Computational cost may limit practical deployment</li>
          <li>Needs further domain adaptation and self-supervised learning</li>
        </ul>
      </section>
    </div>
  </div>
</div>
<div class="deck-footer"><span>LIMITATIONS</span><span>28 / 39</span></div>
