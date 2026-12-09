---
layout: default
---

<div class="slide-frame article-slide">
  <img class="article-image" src="/images/rsgnet-article-screenshot.png" alt="Scientific Reports article page for A deep learning based model for diabetic retinopathy grading, published 30 January 2025" />
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET / CNN</span><span>08 / 29</span></div>

<style>
:global(.article-slide) { display:flex; align-items:center; justify-content:center; }
:global(.article-image) { display:block; width:100%; max-height:680px; object-fit:contain; }
:global(.wide-figure) { display:flex; flex:1; flex-direction:column; align-items:center; justify-content:center; }
:global(.dataset-layout), :global(.architecture-layout), :global(.results-layout) { display:grid; flex:1; align-items:center; gap:28px; }
:global(.dataset-layout), :global(.architecture-layout) { grid-template-columns:1fr .72fr; gap:40px; }
:global(.results-layout) { grid-template-columns:1.16fr .84fr; }
:global(.dataset-note), :global(.architecture-copy), :global(.result-stats) { border-left:2px solid var(--accent); padding-left:16px; }
:global(.layer-stack), :global(.result-stats), :global(.preprocess-list), :global(.setting-list) { display:flex; flex-direction:column; gap:14px; }
:global(.layer-step) { display:flex; justify-content:space-between; gap:20px; border-bottom:1px solid var(--line); padding:12px 4px; }
:global(.layer-step:first-child) { border-top:2px solid var(--ink); }
:global(.rsgnet-slide .slide-heading) { margin-bottom:12px; }
:global(.rsgnet-slide .slide-heading h1) { font-size:28px; }
:global(.rsgnet-slide .lede) { font-size:14px; }
:global(.rsgnet-slide .rsgnet-flowchart) { display:grid; flex:1; min-height:0; grid-template-columns:minmax(145px,1fr) 22px minmax(270px,1.8fr) 22px minmax(145px,1fr) 22px minmax(170px,1.1fr); align-items:stretch; gap:8px; }
:global(.rsgnet-stage) { display:flex; min-width:0; flex-direction:column; justify-content:center; gap:10px; }
:global(.rsgnet-stage-title) { margin:0 0 2px !important; color:var(--accent); font-size:11px !important; letter-spacing:.06em; text-transform:uppercase; }
:global(.rsgnet-flow-node) { border:1px solid var(--line); border-radius:6px; padding:9px 8px; background:#fff; font-size:12px; line-height:1.25; text-align:center; }
:global(.rsgnet-flow-arrow) { display:grid; place-items:center; color:var(--accent); font-size:23px; font-weight:700; }
:global(.rsgnet-block) { display:flex; flex-direction:column; gap:6px; border:1px dashed #b9c8d2; border-radius:8px; padding:9px; }
:global(.rsgnet-block-label) { color:var(--muted); font-size:10px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; }
:global(.rsgnet-flow-layer) { border:1px solid #d5e5d7; border-radius:6px; padding:8px 6px; background:#f3f8f3; font-size:11px; line-height:1.2; text-align:center; }
:global(.rsgnet-pool) { border-color:#ead9a6; background:#fff9e8; }
:global(.rsgnet-head-layer) { border-color:#d6c9df; background:#f7f2fa; }
:global(.rsgnet-output) { border-color:#b9cbdc; background:#f0f6fc; font-weight:700; }
:global(.rsgnet-output small) { display:block; margin-top:4px; color:var(--muted); font-size:10px; font-weight:400; }
:global(.preprocess-split) { grid-template-columns:1.1fr .9fr; }
:global(.preprocess-list > div), :global(.setting-list > div) { display:flex; flex-direction:column; gap:5px; border-top:1px solid var(--line); padding-top:8px; }
:global(.confusion-split) { grid-template-columns:1fr 1fr; }
:global(.data-table .total-row td) { border-top:2px solid var(--ink); font-weight:700; }
:global(.result-stat strong) { display:block; font-size:34px; }
:global(.result-stat span), :global(.result-stat small) { display:block; color:var(--muted); font-size:12px; }
:global(.rsgnet-results-slide .slide-heading) { margin-bottom:10px; }
:global(.rsgnet-results-slide .results-layout) { flex:1; min-height:0; grid-template-columns:1.08fr .92fr; gap:22px; }
:global(.rsgnet-results-slide .curves-figure img) { max-height:330px; }
:global(.rsgnet-results-slide .result-stats) { gap:10px; }
:global(.rsgnet-results-slide .hyperparams-table) { font-size:10px; line-height:1.2; }
:global(.rsgnet-results-slide .hyperparams-table th), :global(.rsgnet-results-slide .hyperparams-table td) { padding:4px 6px; }
:global(.rsgnet-results-slide .hyperparams-table th:first-child), :global(.rsgnet-results-slide .hyperparams-table td:first-child) { width:38%; }
:global(.rsgnet-results-slide .accuracy-stats) { display:grid; grid-template-columns:1fr 1fr; gap:12px; }
:global(.rsgnet-results-slide .result-stat strong) { font-size:26px; }
:global(.confusion-figure) { display:flex; flex:1; min-height:0; align-items:center; justify-content:center; }
:global(.confusion-matrix-art) { display:block; width:100%; max-height:440px; object-fit:contain; }
:global(.swin-article-slide) { display:flex; align-items:center; justify-content:center; }
:global(.swin-article-image) { display:block; width:100%; height:100%; object-fit:contain; }
:global(.open-questions) { display:grid; flex:1; grid-template-columns:repeat(3,1fr); gap:28px; margin-top:28px; }
:global(.open-questions > div) { border-top:1px solid var(--line); padding-top:12px; }
:global(.question-number) { display:block; margin-bottom:14px; color:var(--accent); font-size:12px; font-weight:700; }
</style>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>The RSG-Net workflow prepares images before training</h1>
    <p class="lede">Preprocessing, augmentation, and evaluation form the study pipeline.</p>
  </div>
  <figure class="figure wide-figure">
    <img src="/images/rsgnet-workflow.png" alt="RSG-Net study workflow from Messidor images through preprocessing, augmentation, and evaluation" />
    <figcaption>Workflow reproduced from the RSG-Net paper.</figcaption>
  </figure>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET / CNN</span><span>09 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>Messidor-1 contains 1,200 images across four grades</h1>
    <p class="lede">The study expanded the smaller classes with augmentation.</p>
  </div>
  <div class="dataset-layout">
    <table class="data-table">
      <thead><tr><th>Study grade</th><th>Original images</th><th>After augmentation</th></tr></thead>
      <tbody>
        <tr><td>0</td><td>546</td><td>2,184</td></tr>
        <tr><td>1</td><td>153</td><td>2,040</td></tr>
        <tr><td>2</td><td>247</td><td>2,080</td></tr>
        <tr><td>3</td><td>254</td><td>2,000</td></tr>
        <tr class="total-row"><td>Total</td><td>1,200</td><td>8,304</td></tr>
      </tbody>
    </table>
    <div class="dataset-note">
      <div class="metric-value">4 <span>grades</span></div>
      <p>RSG-Net labels run from 0 to 3. This differs from the five-level clinical scale shown earlier.</p>
    </div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET / CNN</span><span>10 / 29</span></div>

---
## layout: default
---
<div class="slide-frame rsgnet-slide">
  <div class="slide-heading">
    <h1>RSG-Net is a lightweight CNN built from scratch</h1>
    <p class="lede">Retinopathy Severity Grading Net combines a compact architecture with preprocessing and augmentation.</p>
  </div>
  <div class="rsgnet-flowchart" role="img" aria-label="RSG-Net flowchart: histogram equalization, Gaussian-blur denoising, and augmentation for class balance feed two convolution and max-pooling blocks, then flattening, dense 128, batch normalization and dropout, with four-grade softmax and binary sigmoid outputs.">
    <section class="rsgnet-stage">
      <h2 class="rsgnet-stage-title">Preprocessing</h2>
      <div class="rsgnet-flow-node">Histogram equalization</div>
      <div class="rsgnet-flow-node">Gaussian-blur denoising</div>
      <div class="rsgnet-flow-node">Data augmentation<br><small>Address class imbalance</small></div>
    </section>
    <div class="rsgnet-flow-arrow" aria-hidden="true">→</div>
    <section class="rsgnet-stage">
      <h2 class="rsgnet-stage-title">Custom CNN · feature extraction</h2>
      <div class="rsgnet-block">
        <span class="rsgnet-block-label">Block 1</span>
        <div class="rsgnet-flow-layer">Conv2D 32 · 3×3 · ReLU</div>
        <div class="rsgnet-flow-layer">Conv2D 32 · 3×3 · ReLU</div>
        <div class="rsgnet-flow-layer rsgnet-pool">MaxPool2D · 2×2</div>
      </div>
      <div class="rsgnet-block">
        <span class="rsgnet-block-label">Block 2</span>
        <div class="rsgnet-flow-layer">Conv2D 64 · 3×3 · ReLU</div>
        <div class="rsgnet-flow-layer">Conv2D 128 · 3×3 · ReLU</div>
        <div class="rsgnet-flow-layer rsgnet-pool">MaxPool2D · 2×2</div>
      </div>
    </section>
    <div class="rsgnet-flow-arrow" aria-hidden="true">→</div>
    <section class="rsgnet-stage">
      <h2 class="rsgnet-stage-title">Classifier</h2>
      <div class="rsgnet-flow-layer rsgnet-head-layer">Flatten</div>
      <div class="rsgnet-flow-layer rsgnet-head-layer">Dense 128 · ReLU</div>
      <div class="rsgnet-flow-layer rsgnet-head-layer">Batch normalization</div>
      <div class="rsgnet-flow-layer rsgnet-head-layer">Dropout · 0.1</div>
    </section>
    <div class="rsgnet-flow-arrow" aria-hidden="true">→</div>
    <section class="rsgnet-stage">
      <h2 class="rsgnet-stage-title">Two tasks</h2>
      <div class="rsgnet-flow-node rsgnet-output">4-grade classification<small>Dense 4 · Softmax</small></div>
      <div class="rsgnet-flow-node rsgnet-output">Binary classification<small>Dense 1 · Sigmoid</small></div>
    </section>
  </div>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET / CNN</span><span>11 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>Preprocessing targets contrast, noise, and imbalance</h1>
    <p class="lede">The paper applies several image transformations before model training.</p>
  </div>
  <div class="split-layout preprocess-split">
    <figure class="figure preprocess-figure"><img src="/images/rsgnet-augmentation.png" alt="Examples of retinal image preprocessing and augmentation used in RSG-Net" /><figcaption>Preprocessing and augmentation examples.</figcaption></figure>
    <div class="preprocess-list">
      <div><b>Prepare</b><span>Resize to 200 × 200 × 3 and remove dark borders.</span></div>
      <div><b>Enhance</b><span>Use histogram equalization and Gaussian blur denoising.</span></div>
      <div><b>Augment</b><span>Apply flips, rotation, zoom, and brightness or contrast changes.</span></div>
    </div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET / CNN</span><span>12 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>The CNN extracts features before classification</h1>
    <p class="lede">Convolution and pooling layers feed fully connected output layers.</p>
  </div>
  <figure class="figure wide-figure architecture-figure">
    <img src="/images/rsgnet-architecture.png" alt="RSG-Net convolutional architecture with four convolutional blocks and classification heads" />
    <figcaption>RSG-Net architecture and four-grade and binary output heads.</figcaption>
  </figure>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET / CNN</span><span>13 / 29</span></div>

---
## layout: default
---

<div class="slide-frame rsgnet-results-slide">
  <div class="slide-heading">
    <h1>The paper reports test accuracy above 99%</h1>
    <p class="lede">These are study-reported results on Messidor-1, not external clinical validation.</p>
  </div>
  <div class="results-layout">
    <figure class="figure curves-figure"><img src="/images/rsgnet-training-curves.png" alt="Training and validation accuracy and loss curves for RSG-Net" /><figcaption>Training and validation curves.</figcaption></figure>
    <div class="result-stats">
      <table class="data-table hyperparams-table">
        <thead><tr><th>Hyperparameter</th><th>Value</th></tr></thead>
        <tbody>
          <tr><td>Optimizer</td><td>Stochastic gradient descent (SGD)</td></tr>
          <tr><td>Learning rate</td><td>0.001</td></tr>
          <tr><td>Batch size</td><td>64</td></tr>
          <tr><td>Epochs</td><td>30</td></tr>
          <tr><td>Loss function</td><td>Categorical cross-entropy; binary cross-entropy</td></tr>
          <tr><td>Early stopping</td><td>Patience = 10</td></tr>
          <tr><td>ReduceLROnPlateau</td><td>Factor = 0.3; patience = 2</td></tr>
        </tbody>
      </table>
      <div class="accuracy-stats">
        <div class="result-stat"><span>4-grade task</span><strong>99.36%</strong><small>test accuracy</small></div>
        <div class="result-stat"><span>Binary task</span><strong>99.37%</strong><small>test accuracy</small></div>
      </div>
    </div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET RESULTS</span><span>14 / 29</span></div>

---
## layout: default
---

<div class="slide-frame">
  <div class="slide-heading">
    <h1>Confusion matrices show few test errors</h1>
    <p class="lede">Training and test counts for four-grade and binary classification.</p>
  </div>
  <figure class="figure confusion-figure"><img class="confusion-matrix-art" src="/images/rsgnet-confusion-matrices.svg" alt="Four redesigned RSG-Net confusion matrices: four-grade and binary tasks, each showing training and test counts. Teal cells are correct predictions and coral cells are errors." /></figure>
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET RESULTS</span><span>15 / 29</span></div>
