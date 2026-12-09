---
layout: default
---

<div class="slide-frame swin-article-slide">
  <img class="swin-article-image" src="/images/swin-article-screenshot.png" alt="Article page for Enhancing DR Classification with Swin Transformer and Shifted Window Attention, published June 2025" />
</div>
<div class="deck-footer"><span>METHOD 1 / RSG-NET LIMITS</span><span>16 / 29</span></div>

<style>
:global(.compare-layout) { display:grid; flex:1; grid-template-columns:1fr .3fr 1fr; align-items:center; gap:28px; }
:global(.swin-split) { grid-template-columns:1fr 1fr; }
:global(.compare-column) { min-width:0; }
:global(.compare-label) { margin-bottom:12px; color:var(--accent); font-size:11px; font-weight:700; }
:global(.compare-column h2), :global(.compare-column p) { text-align:center; }
:global(.compare-join) { border-top:1px solid var(--line); padding-top:10px; text-align:center; }
:global(.patch-grid) { display:grid; width:min(250px,100%); aspect-ratio:1; grid-template-columns:repeat(3,1fr); gap:5px; margin:0 auto 14px; }
:global(.patch-grid i) { border:1px solid var(--line); background:#f3f6f8; }
:global(.cnn-grid i:nth-child(2n)) { background:#d9efed; }
:global(.cnn-grid i:nth-child(3n)) { background:#f4d0c3; }
:global(.attention-grid) { background:repeating-linear-gradient(45deg,#fff,#fff 12px,#eef2f5 13px,#eef2f5 14px); }
:global(.swin-results-grid) { display:grid; flex:1; min-height:0; grid-template-columns:1.75fr 1fr; align-items:start; gap:28px; }
:global(.swin-results-panel h2) { margin:0 0 12px; font-size:18px; }
:global(.swin-results-table) { width:100%; table-layout:fixed; font-size:11px; }
:global(.swin-results-table th), :global(.swin-results-table td) { padding:8px 5px; }
:global(.swin-results-table th) { text-transform:none; font-size:10px; }
:global(.swin-results-table .group-heading) { border-bottom:1px solid var(--line); text-align:center; }
:global(.swin-results-table td:first-child), :global(.swin-results-table th:first-child) { font-weight:700; }
:global(.swin-results-table .overall-row td) { border-top:2px solid var(--ink); font-weight:700; }
:global(.swin-results-table .row-spacer td) { height:34px; padding:0; border:0; }
:global(.swin-results-note) { margin-top:10px !important; color:var(--muted) !important; font-size:11px; }
:global(.cnn-vit-layout) { display:grid; flex:1; min-height:0; grid-template-columns:.9fr 1.1fr; align-items:center; gap:36px; }
:global(.cnn-vit-images) { display:flex; flex-direction:column; gap:12px; }
:global(.cnn-vit-images figure) { margin:0; }
:global(.cnn-vit-images img) { width:100%; max-height:200px; object-fit:contain; }
:global(.cnn-vit-images figcaption) { margin-top:3px; color:var(--muted); font-size:11px; text-align:center; }
:global(.feature-table) { table-layout:fixed; font-size:13px; }
:global(.feature-table th), :global(.feature-table td) { padding:12px 10px; }
:global(.feature-table th:first-child), :global(.feature-table td:first-child) { width:24%; font-weight:700; }
:global(.vit-swin-animation) { display:grid; flex:1; min-height:0; grid-template-columns:1fr 1fr; gap:24px; align-items:stretch; }
:global(.attention-panel) { display:flex; min-width:0; min-height:0; height:100%; flex-direction:column; border-top:3px solid var(--accent); padding-top:10px; }
:global(.attention-panel h2) { flex:none; margin:0 0 4px; font-size:18px; }
:global(.attention-diagram) { display:block; flex:1; min-height:0; width:100%; height:100%; margin:5px auto; }
:global(.diagram-patch) { stroke:#fff; stroke-width:1.2; fill:#e5efee; }
:global(.vit-grid-outline) { fill:none; stroke:#647f80; stroke-width:2; }
:global(.vit-query) { fill:#087f82; fill-opacity:.28; stroke:#006b6d; stroke-width:4; }
:global(.swin-patch-a) { fill:#d6ebe6; fill-opacity:.62; }
:global(.swin-patch-b) { fill:#e5def0; fill-opacity:.62; }
:global(.swin-patch-c) { fill:#f5e9c9; fill-opacity:.62; }
:global(.swin-patch-d) { fill:#f1d8d1; fill-opacity:.62; }
:global(.swin-window) { fill:none; stroke:#667f77; stroke-width:2.5; }
:global(.swin-query) { fill:#fff; fill-opacity:.35; stroke-width:4; }
:global(.swin-query-a) { stroke:#087f82; }
:global(.swin-query-b) { stroke:#7758a6; }
:global(.swin-query-c) { stroke:#be841f; }
:global(.swin-query-d) { stroke:#c45c45; }
:global(.swin-shift-window) { fill:none; stroke:#d97732; stroke-width:4; stroke-dasharray:10 6; }
:global(.swin-shift-query) { fill:#fff; fill-opacity:.36; stroke:#c45c19; stroke-width:4; }
</style>

---
## layout: default
---
<div class="slide-frame cnn-vit-slide">
  <div class="slide-heading">
    <h1>CNNs and ViTs build image features differently</h1>
    <p class="lede">Their architectures differ in how they represent visual relationships and compute features.</p>
  </div>
  <div class="cnn-vit-layout">
    <div class="cnn-vit-images">
      <figure><img src="/images/cnn-comparison.png" alt="CNN feature extraction and classification architecture" /><figcaption>Convolutional neural network (CNN)</figcaption></figure>
      <figure><img src="/images/vit-comparison.png" alt="Vision Transformer image patches, transformer encoder, and classification head" /><figcaption>Vision Transformer (ViT)</figcaption></figure>
    </div>
    <table class="data-table feature-table">
      <thead><tr><th>Feature</th><th>CNN</th><th>ViT</th></tr></thead>
      <tbody>
        <tr><td>Feature relationships</td><td>Local-to-global</td><td>Global relationships</td></tr>
        <tr><td>Architecture &amp; feature extraction</td><td>Convolutional layers with filters and pooling</td><td>Transformer encoder with multi-head self-attention feature extraction</td></tr>
        <tr><td>Computational complexity</td><td>Localized convolution operations</td><td>Quadratic self-attention complexity</td></tr>
      </tbody>
    </table>
  </div>
</div>
<div class="deck-footer"><span>METHOD 2 / CNN &amp; VIT COMPARISON</span><span>17 / 29</span></div>

---
## layout: default
---
<div class="slide-frame">
  <div class="slide-heading">
    <h1>The Swin study combines attention with image enhancement</h1>
    <p class="lede">Its pipeline includes cropping, CLAHE, and shifted-window feature extraction.</p>
  </div>
  <div class="split-layout swin-split">
    <figure class="figure swin-figure"><img src="/images/swin-method-figure.png" alt="Swin Transformer diabetic retinopathy pipeline from the study" /><figcaption>Study pipeline and model components.</figcaption></figure>
    <div class="setting-list">
      <div><b>Architecture</b><span>Hierarchical Swin Transformer<br>Shifted-window self-attention</span></div>
      <div><b>ViT characteristics</b><span>Global attention<br>Long-range dependencies</span></div>
      <div><b>Computational efficiency</b><span>Reduced complexity<br>Cross-window learning</span></div>
      <div><b>Preprocessing</b><span>Image cropping<br>CLAHE (Contrast Limited Adaptive Histogram Equalization)</span></div>
      <div><b>Training configuration</b><span>Patch size: 16 × 16<br>Learning rate: 0.001<br>Batch size: 32<br>Epochs: 200<br>Early stopping: 15 epochs</span></div>
    </div>
  </div>
</div>
<div class="deck-footer"><span>METHOD 2 / SWIN TRANSFORMER</span><span>18 / 29</span></div>

---
## layout: default
---
<div class="slide-frame vit-swin-slide">
  <div class="slide-heading"><h1>ViT vs. Swin: global and window attention</h1></div>
  <div v-if="$nav.currentPage === 19" class="vit-swin-animation">
    <section class="attention-panel"><h2>Vision Transformer (ViT)</h2><svg class="attention-diagram" viewBox="0 0 640 540" role="img" aria-label="A focus box sweeps sequentially across a 24 by 24 patch grid, attending across the full image.">
        <defs><pattern id="vitPatchGrid" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#e5efee" stroke="#ffffff" stroke-width="1.2"/></pattern></defs>
        <rect x="80" y="30" width="480" height="480" fill="url(#vitPatchGrid)"/>
        <rect class="vit-grid-outline" fill="none" stroke="#647f80" stroke-width="2" x="80" y="30" width="480" height="480"/>
        <rect class="vit-query" fill="#087f82" fill-opacity=".28" stroke="#006b6d" stroke-width="4" x="80" y="30" width="40" height="40" rx="3">
          <animate attributeName="x" values="80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;520" dur="25s" calcMode="discrete" repeatCount="indefinite"/>
          <animate attributeName="y" values="30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;30;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;50;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;70;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;90;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;110;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;130;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;150;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;170;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;190;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;210;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;230;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;250;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;270;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;290;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;310;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;330;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;350;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;370;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;390;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;410;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;430;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;450;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470;470" dur="25s" calcMode="discrete" repeatCount="indefinite"/>
        </rect>
      </svg></section>
    <section class="attention-panel"><h2>Swin Transformer</h2><svg class="attention-diagram" viewBox="0 0 640 540" role="img" aria-label="Four focus boxes scan four 12 by 12 windows in parallel on a 24 by 24 patch grid, then nine focus boxes scan shifted windows for the next layer.">
        <defs>
          <pattern id="swinPatchGrid" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#e5efee" stroke="#ffffff" stroke-width="1.2"/></pattern>
          <clipPath id="swinGridClip"><rect x="80" y="30" width="480" height="480"/></clipPath>
        </defs>
        <rect x="80" y="30" width="480" height="480" fill="url(#swinPatchGrid)"/>
        <rect class="swin-patch-a" fill="#d6ebe6" fill-opacity=".62" x="80" y="30" width="240" height="240"/>
        <rect class="swin-patch-b" fill="#e5def0" fill-opacity=".62" x="320" y="30" width="240" height="240"/>
        <rect class="swin-patch-c" fill="#f5e9c9" fill-opacity=".62" x="80" y="270" width="240" height="240"/>
        <rect class="swin-patch-d" fill="#f1d8d1" fill-opacity=".62" x="320" y="270" width="240" height="240"/>
        <g class="swin-window-layer">
          <rect class="swin-window" fill="none" stroke="#667f77" stroke-width="2.5" x="80" y="30" width="240" height="240"/>
          <rect class="swin-window" fill="none" stroke="#667f77" stroke-width="2.5" x="320" y="30" width="240" height="240"/>
          <rect class="swin-window" fill="none" stroke="#667f77" stroke-width="2.5" x="80" y="270" width="240" height="240"/>
          <rect class="swin-window" fill="none" stroke="#667f77" stroke-width="2.5" x="320" y="270" width="240" height="240"/>
          <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.92;1" dur="12s" fill="freeze"/>
        </g>
        <rect class="swin-query swin-query-a" fill="#ffffff" fill-opacity=".35" stroke="#087f82" stroke-width="4" x="80" y="30" width="40" height="40" rx="3">
          <animate attributeName="x" values="80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="y" values="30;30;30;30;30;30;30;30;30;30;30;50;50;50;50;50;50;50;50;50;50;50;70;70;70;70;70;70;70;70;70;70;70;90;90;90;90;90;90;90;90;90;90;90;110;110;110;110;110;110;110;110;110;110;110;130;130;130;130;130;130;130;130;130;130;130;150;150;150;150;150;150;150;150;150;150;150;170;170;170;170;170;170;170;170;170;170;170;190;190;190;190;190;190;190;190;190;190;190;210;210;210;210;210;210;210;210;210;210;210;230;230;230;230;230;230;230;230;230;230;230" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.92;1" dur="12s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-query-b" fill="#ffffff" fill-opacity=".35" stroke="#7758a6" stroke-width="4" x="320" y="30" width="40" height="40" rx="3">
          <animate attributeName="x" values="320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="y" values="30;30;30;30;30;30;30;30;30;30;30;50;50;50;50;50;50;50;50;50;50;50;70;70;70;70;70;70;70;70;70;70;70;90;90;90;90;90;90;90;90;90;90;90;110;110;110;110;110;110;110;110;110;110;110;130;130;130;130;130;130;130;130;130;130;130;150;150;150;150;150;150;150;150;150;150;150;170;170;170;170;170;170;170;170;170;170;170;190;190;190;190;190;190;190;190;190;190;190;210;210;210;210;210;210;210;210;210;210;210;230;230;230;230;230;230;230;230;230;230;230" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.92;1" dur="12s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-query-c" fill="#ffffff" fill-opacity=".35" stroke="#be841f" stroke-width="4" x="80" y="270" width="40" height="40" rx="3">
          <animate attributeName="x" values="80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280;80;100;120;140;160;180;200;220;240;260;280" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="y" values="270;270;270;270;270;270;270;270;270;270;270;290;290;290;290;290;290;290;290;290;290;290;310;310;310;310;310;310;310;310;310;310;310;330;330;330;330;330;330;330;330;330;330;330;350;350;350;350;350;350;350;350;350;350;350;370;370;370;370;370;370;370;370;370;370;370;390;390;390;390;390;390;390;390;390;390;390;410;410;410;410;410;410;410;410;410;410;410;430;430;430;430;430;430;430;430;430;430;430;450;450;450;450;450;450;450;450;450;450;450;470;470;470;470;470;470;470;470;470;470;470" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.92;1" dur="12s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-query-d" fill="#ffffff" fill-opacity=".35" stroke="#c45c45" stroke-width="4" x="320" y="270" width="40" height="40" rx="3">
          <animate attributeName="x" values="320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520;320;340;360;380;400;420;440;460;480;500;520" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="y" values="270;270;270;270;270;270;270;270;270;270;270;290;290;290;290;290;290;290;290;290;290;290;310;310;310;310;310;310;310;310;310;310;310;330;330;330;330;330;330;330;330;330;330;330;350;350;350;350;350;350;350;350;350;350;350;370;370;370;370;370;370;370;370;370;370;370;390;390;390;390;390;390;390;390;390;390;390;410;410;410;410;410;410;410;410;410;410;410;430;430;430;430;430;430;430;430;430;430;430;450;450;450;450;450;450;450;450;450;450;450;470;470;470;470;470;470;470;470;470;470;470" dur="12s" calcMode="discrete" fill="freeze"/>
          <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.92;1" dur="12s" fill="freeze"/>
        </rect>
        <g class="swin-shift-layer" opacity="0" clip-path="url(#swinGridClip)">
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="-40" y="-90" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="200" y="-90" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="440" y="-90" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="-40" y="150" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="200" y="150" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="440" y="150" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="-40" y="390" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="200" y="390" width="240" height="240"/>
          <rect class="swin-shift-window" fill="none" stroke="#d97732" stroke-width="4" stroke-dasharray="10 6" x="440" y="390" width="240" height="240"/>
          <animate attributeName="opacity" from="0" to="1" begin="12s" dur="0.8s" fill="freeze"/>
        </g>
        <g class="swin-shift-query-layer" clip-path="url(#swinGridClip)">
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="-40" y="-90" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="-90;-90;-90;-90;-90;-90;-90;-90;-90;-90;-90;-70;-70;-70;-70;-70;-70;-70;-70;-70;-70;-70;-50;-50;-50;-50;-50;-50;-50;-50;-50;-50;-50;-30;-30;-30;-30;-30;-30;-30;-30;-30;-30;-30;-10;-10;-10;-10;-10;-10;-10;-10;-10;-10;-10;10;10;10;10;10;10;10;10;10;10;10;30;30;30;30;30;30;30;30;30;30;30;50;50;50;50;50;50;50;50;50;50;50;70;70;70;70;70;70;70;70;70;70;70;90;90;90;90;90;90;90;90;90;90;90;110;110;110;110;110;110;110;110;110;110;110" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="200" y="-90" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="-90;-90;-90;-90;-90;-90;-90;-90;-90;-90;-90;-70;-70;-70;-70;-70;-70;-70;-70;-70;-70;-70;-50;-50;-50;-50;-50;-50;-50;-50;-50;-50;-50;-30;-30;-30;-30;-30;-30;-30;-30;-30;-30;-30;-10;-10;-10;-10;-10;-10;-10;-10;-10;-10;-10;10;10;10;10;10;10;10;10;10;10;10;30;30;30;30;30;30;30;30;30;30;30;50;50;50;50;50;50;50;50;50;50;50;70;70;70;70;70;70;70;70;70;70;70;90;90;90;90;90;90;90;90;90;90;90;110;110;110;110;110;110;110;110;110;110;110" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="440" y="-90" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="-90;-90;-90;-90;-90;-90;-90;-90;-90;-90;-90;-70;-70;-70;-70;-70;-70;-70;-70;-70;-70;-70;-50;-50;-50;-50;-50;-50;-50;-50;-50;-50;-50;-30;-30;-30;-30;-30;-30;-30;-30;-30;-30;-30;-10;-10;-10;-10;-10;-10;-10;-10;-10;-10;-10;10;10;10;10;10;10;10;10;10;10;10;30;30;30;30;30;30;30;30;30;30;30;50;50;50;50;50;50;50;50;50;50;50;70;70;70;70;70;70;70;70;70;70;70;90;90;90;90;90;90;90;90;90;90;90;110;110;110;110;110;110;110;110;110;110;110" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="-40" y="150" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="150;150;150;150;150;150;150;150;150;150;150;170;170;170;170;170;170;170;170;170;170;170;190;190;190;190;190;190;190;190;190;190;190;210;210;210;210;210;210;210;210;210;210;210;230;230;230;230;230;230;230;230;230;230;230;250;250;250;250;250;250;250;250;250;250;250;270;270;270;270;270;270;270;270;270;270;270;290;290;290;290;290;290;290;290;290;290;290;310;310;310;310;310;310;310;310;310;310;310;330;330;330;330;330;330;330;330;330;330;330;350;350;350;350;350;350;350;350;350;350;350" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="200" y="150" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="150;150;150;150;150;150;150;150;150;150;150;170;170;170;170;170;170;170;170;170;170;170;190;190;190;190;190;190;190;190;190;190;190;210;210;210;210;210;210;210;210;210;210;210;230;230;230;230;230;230;230;230;230;230;230;250;250;250;250;250;250;250;250;250;250;250;270;270;270;270;270;270;270;270;270;270;270;290;290;290;290;290;290;290;290;290;290;290;310;310;310;310;310;310;310;310;310;310;310;330;330;330;330;330;330;330;330;330;330;330;350;350;350;350;350;350;350;350;350;350;350" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="440" y="150" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="150;150;150;150;150;150;150;150;150;150;150;170;170;170;170;170;170;170;170;170;170;170;190;190;190;190;190;190;190;190;190;190;190;210;210;210;210;210;210;210;210;210;210;210;230;230;230;230;230;230;230;230;230;230;230;250;250;250;250;250;250;250;250;250;250;250;270;270;270;270;270;270;270;270;270;270;270;290;290;290;290;290;290;290;290;290;290;290;310;310;310;310;310;310;310;310;310;310;310;330;330;330;330;330;330;330;330;330;330;330;350;350;350;350;350;350;350;350;350;350;350" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="-40" y="390" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160;-40;-20;0;20;40;60;80;100;120;140;160" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="390;390;390;390;390;390;390;390;390;390;390;410;410;410;410;410;410;410;410;410;410;410;430;430;430;430;430;430;430;430;430;430;430;450;450;450;450;450;450;450;450;450;450;450;470;470;470;470;470;470;470;470;470;470;470;490;490;490;490;490;490;490;490;490;490;490;510;510;510;510;510;510;510;510;510;510;510;530;530;530;530;530;530;530;530;530;530;530;550;550;550;550;550;550;550;550;550;550;550;570;570;570;570;570;570;570;570;570;570;570;590;590;590;590;590;590;590;590;590;590;590" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="200" y="390" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400;200;220;240;260;280;300;320;340;360;380;400" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="390;390;390;390;390;390;390;390;390;390;390;410;410;410;410;410;410;410;410;410;410;410;430;430;430;430;430;430;430;430;430;430;430;450;450;450;450;450;450;450;450;450;450;450;470;470;470;470;470;470;470;470;470;470;470;490;490;490;490;490;490;490;490;490;490;490;510;510;510;510;510;510;510;510;510;510;510;530;530;530;530;530;530;530;530;530;530;530;550;550;550;550;550;550;550;550;550;550;550;570;570;570;570;570;570;570;570;570;570;570;590;590;590;590;590;590;590;590;590;590;590" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        <rect class="swin-query swin-shift-query" fill="#ffffff" fill-opacity=".36" stroke="#c45c19" stroke-width="4" x="440" y="390" width="40" height="40" rx="3" opacity="0">
          <animate attributeName="x" values="440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640;440;460;480;500;520;540;560;580;600;620;640" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="y" values="390;390;390;390;390;390;390;390;390;390;390;410;410;410;410;410;410;410;410;410;410;410;430;430;430;430;430;430;430;430;430;430;430;450;450;450;450;450;450;450;450;450;450;450;470;470;470;470;470;470;470;470;470;470;470;490;490;490;490;490;490;490;490;490;490;490;510;510;510;510;510;510;510;510;510;510;510;530;530;530;530;530;530;530;530;530;530;530;550;550;550;550;550;550;550;550;550;550;550;570;570;570;570;570;570;570;570;570;570;570;590;590;590;590;590;590;590;590;590;590;590" dur="12s" calcMode="discrete" fill="freeze" begin="12.8s"/>
          <animate attributeName="opacity" from="0" to="1" begin="12.8s" dur="0.35s" fill="freeze"/>
        </rect>
        </g>
      </svg></section>
  </div>
</div>
<div class="deck-footer"><span>METHOD 2 / VIT VS SWIN</span><span>19 / 29</span></div>
---
layout: default
---
<div class="slide-frame swin-results-slide">
  <div class="slide-heading">
    <h1>IDRiD scores rise with preprocessing</h1>
    <p class="lede">Class-level precision, recall, and F1 scores; APTOS shows the preprocessed results.</p>
  </div>
  <div class="swin-results-grid">
    <section class="swin-results-panel">
      <h2>IDRiD: without vs. with preprocessing</h2>
      <table class="data-table swin-results-table">
        <thead>
          <tr><th rowspan="2">Class</th><th colspan="3" class="group-heading">Without preprocessing</th><th colspan="3" class="group-heading">With preprocessing</th></tr>
          <tr><th>Precision</th><th>Recall</th><th>F1</th><th>Precision</th><th>Recall</th><th>F1</th></tr>
        </thead>
        <tbody>
          <tr><td>Grade 0</td><td>0.45</td><td>0.38</td><td>0.41</td><td>0.96</td><td>1.00</td><td>0.98</td></tr>
          <tr><td>Grade 1</td><td>0.00</td><td>0.00</td><td>0.00</td><td>1.00</td><td>1.00</td><td>1.00</td></tr>
          <tr><td>Grade 2</td><td>0.37</td><td>0.78</td><td>0.51</td><td>0.92</td><td>0.92</td><td>0.92</td></tr>
          <tr><td>Grade 3</td><td>0.67</td><td>0.21</td><td>0.32</td><td>0.92</td><td>0.86</td><td>0.89</td></tr>
          <tr><td>Grade 4</td><td>1.00</td><td>0.08</td><td>0.14</td><td>1.00</td><td>1.00</td><td>1.00</td></tr>
          <tr class="overall-row"><td>Overall</td><td>—</td><td>—</td><td>—</td><td>0.96</td><td>0.96</td><td>0.96</td></tr>
        </tbody>
      </table>
      <p class="swin-results-note">Overall score without preprocessing was not provided.</p>
    </section>
    <section class="swin-results-panel">
      <h2>APTOS: with preprocessing</h2>
      <table class="data-table swin-results-table">
        <thead><tr><th>Class</th><th>Precision</th><th>Recall</th><th>F1</th></tr></thead>
        <tbody>
          <tr class="row-spacer"><td colspan="4"></td></tr>
          <tr><td>Grade 0</td><td>0.94</td><td>0.98</td><td>0.96</td></tr>
          <tr><td>Grade 1</td><td>0.86</td><td>0.68</td><td>0.76</td></tr>
          <tr><td>Grade 2</td><td>0.82</td><td>0.89</td><td>0.86</td></tr>
          <tr><td>Grade 3</td><td>0.81</td><td>0.68</td><td>0.74</td></tr>
          <tr><td>Grade 4</td><td>0.88</td><td>0.77</td><td>0.82</td></tr>
          <tr class="overall-row"><td>Overall</td><td>0.86</td><td>0.80</td><td>0.83</td></tr>
        </tbody>
      </table>
    </section>
  </div>
</div>
<div class="deck-footer"><span>METHOD 2 / SWIN RESULTS</span><span>20 / 29</span></div>
