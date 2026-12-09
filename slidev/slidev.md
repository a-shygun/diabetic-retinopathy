---
theme: default
title: "Which Architecture Generalizes Best? A Cross-Dataset Benchmark of CNN, Transformer, and Mamba Models for Diabetic Retinopathy Grading"
aspectRatio: '16/9'
duration: 25min
timer: countdown
colorSchema: light
layout: cover
class: cover-page
defaults:
  transition: fade
addons:
  - slidev-addon-studio
---
<div class="hero-cover">
  <div class="hero-copy">
    <div class="cover-kicker">RESEARCH TALK / RETINAL AI</div>
    <h1>CNNs, Transformers, and Hybrids: Comparing Deep Learning Methods for Diabetic Retinopathy Detection</h1>
    <p class="hero-subtitle">A cross-dataset benchmark of CNN, transformer, and Mamba models</p>
    <div class="hero-byline">Amir Shygun Nasab <span>December 2026</span></div>
  </div>
  <div class="hero-image"><img src="/images/cover-eye.jpeg" alt="Retinal image used to introduce diabetic retinopathy" /></div>
</div>

<!--
Opening: compare three ways of reading retinal images, from local lesion features to wider context and their combination.
-->

<style>
:global(:root) { --ink:#17283e; --muted:#435166; --accent:#006b70; --line:#b8c2cc; }
:global(html), :global(body) { background:#fff; }
:global(.slidev-layout) { position:relative; box-sizing:border-box; overflow:hidden; padding:34px 48px 46px !important; background:#fff; color:var(--ink); font:16px/1.4 Arial,Helvetica,sans-serif; }
:global(.slidev-layout h1) { margin:0; font-size:32px; line-height:1.1; }
:global(.slidev-layout h2) { margin:0; font-size:20px; line-height:1.2; }
:global(.slidev-layout p) { margin:0; }
:global(.slidev-layout figure) { margin:0; }
:global(.slidev-layout img) { display:block; max-width:100%; }
:global(.slidev-layout.cover-page), :global(.cover-page .slidev-layout) { padding:0 !important; }
:global(.hero-cover) { position:absolute; inset:0; display:grid; grid-template-columns:48% 52%; }
:global(.hero-copy) { z-index:1; display:flex; flex-direction:column; justify-content:center; padding:8% 7% 8% 11%; }
:global(.slidev-layout .hero-copy h1) { max-width:460px; font-size:29px; line-height:1.05; }
:global(.hero-subtitle) { max-width:430px; margin-top:20px !important; color:var(--muted); font-size:20px; }
:global(.hero-byline) { display:flex; flex-wrap:wrap; gap:18px; margin-top:45px; color:var(--muted); font-size:14px; }
:global(.hero-image) { min-width:0; overflow:hidden; }
:global(.hero-image img) { width:100%; height:100%; object-fit:cover; object-position:90% center; }
:global(.cover-kicker), :global(.eyebrow) { color:var(--accent); font-size:11px; font-weight:700; letter-spacing:.12em; text-transform:uppercase; }
:global(.cover-kicker) { margin-bottom:20px; }
:global(.slide-frame) { display:flex; height:100%; flex-direction:column; }
:global(.slide-heading) { margin-bottom:20px; }
:global(.slide-heading .eyebrow) { margin-bottom:10px; }
:global(.lede) { margin-top:8px !important; color:#3f4d61 !important; }
:global(.deck-footer) { position:absolute; right:48px; bottom:14px; left:48px; display:flex; justify-content:space-between; border-top:1px solid var(--line); padding-top:7px; color:#344257; font-size:10px; }
:global(.paper-stamp) { display:flex; flex-wrap:wrap; gap:24px; margin-top:36px; border-block:1px solid var(--line); padding:12px 0; color:var(--accent); font-size:11px; }
:global(.section-open) { justify-content:center; }
:global(.section-open h1) { max-width:780px; font-size:40px; }
:global(.section-open .lede) { max-width:710px; font-size:19px; }
:global(.metric-row) { display:grid; grid-template-columns:1fr 1.05fr 1fr; align-items:end; gap:20px; margin:48px 3% 24px; }
:global(.muted), :global(.section-note), :global(.figure figcaption) { color:var(--muted); }
:global(.split-layout) { display:grid; flex:1; align-items:center; gap:28px; min-height:0; }
:global(.split-layout > *), :global(.grade-layout > *), :global(.dataset-layout > *), :global(.architecture-layout > *), :global(.results-layout > *) { min-width:0; }
:global(.figure img), :global(.wide-figure img) { width:100%; max-height:340px; object-fit:contain; }
:global(.metric-value) { font-size:56px; font-weight:700; line-height:1; white-space:nowrap; }
:global(.metric-value span) { margin-left:4px; font-size:.5em; }
:global(.metric-value.accent) { color:var(--accent); }
:global(.metric-label) { margin-top:8px; color:#435166; font-size:14px; }
:global(.data-table) { width:100%; border-collapse:collapse; font-size:13px; color:var(--ink); }
:global(.data-table th), :global(.data-table td) { border-bottom:1px solid var(--line); padding:8px; text-align:left; vertical-align:top; }
:global(.data-table th) { border-bottom:2px solid var(--ink); font-size:11px; color:var(--ink); text-transform:uppercase; }

:global(.slidev-layout .muted), :global(.slidev-layout .section-note), :global(.slidev-layout .figure figcaption) { color:#435166 !important; }
:global(.slidev-layout small) { color:#3e4b5d; }
:global(.slidev-layout .limits-row), :global(.slidev-layout .shortcomings-list ul), :global(.slidev-layout .dr-reference-list) { color:var(--ink); }
:global(.slidev-layout .fusion-dataset-note p), :global(.slidev-layout .fusion-result-details p), :global(.slidev-layout .fusion-architecture-node small) { color:#3e4b5d; }
:global(.slidev-layout .fusion-class-caption), :global(.slidev-layout .fusion-cm-table caption), :global(.slidev-layout .swin-results-note) { color:#435166 !important; }
:global(.slidev-layout .deck-footer) { color:#344257; }

</style>

---
src: ./helper/introduction.md
---

<!-- Introduction section -->

---
src: ./helper/disease-overview.md
---

<!-- Disease overview: slides 3–7 -->

---
src: ./helper/method-1.md
---

<!-- Method 1 section -->

---
src: ./helper/method-2.md
---

<!-- Method 2 section -->

---
src: ./helper/method-3.md
---

<!-- Method 3 section -->

---
src: ./helper/results-gaps-future.md
---

<!-- Results Gaps Future section -->

---
src: ./helper/references.md
---

<!-- Final references slide -->

