---
layout: default
---

<div class="slide-frame">
  <div class="slide-heading">
    <h1>Diabetes prevalence has risen over time</h1>
    <p class="lede">Age-adjusted prevalence among U.S. adults age 18 and older</p>
  </div>
  <div class="diabetes-trend">
    <svg class="diabetes-chart-svg" viewBox="0 0 1020 420" role="img" aria-labelledby="diabetes-chart-title diabetes-chart-desc">
      <title id="diabetes-chart-title">Diabetes prevalence in U.S. adults, 2001–2035</title>
      <desc id="diabetes-chart-desc">Animated line chart with observed estimates through 2020 and dashed illustrative projections through 2035. The projected trends continue increases in total and diagnosed diabetes and a gradual rise in undiagnosed diabetes.</desc>
      <g class="chart-grid">
        <line x1="82" y1="325" x2="900" y2="325"/><line x1="82" y1="277.5" x2="900" y2="277.5"/>
        <line x1="82" y1="230" x2="900" y2="230"/><line x1="82" y1="182.5" x2="900" y2="182.5"/>
        <line x1="82" y1="135" x2="900" y2="135"/><line x1="82" y1="87.5" x2="900" y2="87.5"/><line x1="82" y1="40" x2="900" y2="40"/>
      </g>
      <g class="chart-labels">
        <text x="66" y="330" text-anchor="end">0%</text><text x="66" y="282" text-anchor="end">3%</text>
        <text x="66" y="235" text-anchor="end">6%</text><text x="66" y="187" text-anchor="end">9%</text>
        <text x="66" y="140" text-anchor="end">12%</text><text x="66" y="92" text-anchor="end">15%</text><text x="66" y="45" text-anchor="end">18%</text>
        <text x="120" y="357" text-anchor="middle">2001–04</text><text x="240" y="357" text-anchor="middle">2005–08</text>
        <text x="360" y="357" text-anchor="middle">2009–12</text><text x="480" y="357" text-anchor="middle">2013–16</text><text x="600" y="357" text-anchor="middle">2017–20</text>
        <text x="700" y="357" text-anchor="middle">2025</text><text x="800" y="357" text-anchor="middle">2030</text><text x="900" y="357" text-anchor="middle">2035</text>
      </g>
      <path class="trend-line total-line" pathLength="1000" d="M120 162 L240 157 L360 148 L480 135 L600 116"/>
      <path class="trend-line diagnosed-line" pathLength="1000" d="M120 213 L240 205 L360 197 L480 176 L600 167"/>
      <path class="trend-line undiagnosed-line" pathLength="1000" d="M120 274 L240 279 L360 274 L480 284 L600 274"/>
      <path class="forecast-line forecast-total" d="M600 116 L700 100 L800 87 L900 72"/>
      <path class="forecast-line forecast-diagnosed" d="M600 167 L700 156 L800 145 L900 133"/>
      <path class="forecast-line forecast-undiagnosed" d="M600 274 L700 270 L800 265 L900 260"/>
      <g class="line-end-labels">
        <text x="910" y="76" class="total-label">Total diabetes</text>
        <text x="910" y="137" class="diagnosed-label">Diagnosed</text>
        <text x="910" y="264" class="undiagnosed-label">Undiagnosed</text>
      </g>
      <line class="forecast-key" x1="682" y1="393" x2="728" y2="393"/><text class="forecast-key-label" x="738" y="398">Illustrative projection</text>
    </svg>
    <aside class="dr-stat"><strong>≈ 1 in 3</strong><span>people with diabetes over 40 have signs of DR</span></aside>
  </div>
</div>
<div class="deck-footer"><span>THE CLINICAL CONTEXT</span><span>02 / 29</span></div>

<style>
:global(.diabetes-trend) { display:grid; grid-template-columns:minmax(0,1fr) minmax(150px,170px); align-items:center; gap:18px; flex:1; min-width:0; min-height:0; }
:global(.diabetes-chart-svg) { display:block; width:100%; min-width:0; height:auto; max-height:310px; overflow:visible; }
:global(.chart-grid line) { stroke:#d7e0e8; stroke-width:1.5; }
:global(.chart-labels text) { fill:#64748b; font:15px Arial,Helvetica,sans-serif; }
:global(.trend-line) { fill:none; stroke-width:5; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1000; stroke-dashoffset:1000; animation:draw-trend 2.2s ease-out forwards; }
:global(.total-line) { stroke:#929292; animation-delay:.1s; }
:global(.diagnosed-line) { stroke:#4f9bd7; animation-delay:.55s; }
:global(.undiagnosed-line) { stroke:#ed7d31; animation-delay:1s; }
:global(.forecast-line) { fill:none; stroke-width:4; stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:9 8; opacity:0; animation:show-forecast .8s ease-out forwards; }
:global(.forecast-total) { stroke:#929292; animation-delay:2.2s; }
:global(.forecast-diagnosed) { stroke:#4f9bd7; animation-delay:2.45s; }
:global(.forecast-undiagnosed) { stroke:#ed7d31; animation-delay:2.7s; }
:global(.forecast-key) { stroke:#64748b; stroke-width:3; stroke-dasharray:7 6; }
:global(.forecast-key-label) { fill:#64748b; font:13px Arial,Helvetica,sans-serif; }
:global(.line-end-labels text) { font:700 15px Arial,Helvetica,sans-serif; opacity:0; animation:show-trend-label .45s ease-out forwards; }
:global(.total-label) { fill:#777; animation-delay:2.1s !important; }
:global(.diagnosed-label) { fill:#4f9bd7; animation-delay:2.5s !important; }
:global(.undiagnosed-label) { fill:#ed7d31; animation-delay:2.9s !important; }
@keyframes draw-trend { to { stroke-dashoffset:0; } }
@keyframes show-trend-label { to { opacity:1; } }
@keyframes show-forecast { to { opacity:1; } }
:global(.dr-stat) { display:flex; min-width:0; flex-direction:column; gap:8px; border-left:2px solid var(--accent); padding-left:16px; }
:global(.dr-stat strong) { color:var(--accent); font-size:30px; }
:global(.dr-stat span) { font-size:14px; line-height:1.35; }
:global(.projection-line) { display:flex; align-items:center; gap:10px; color:var(--muted); font-size:12px; }
:global(.projection-line i) { height:2px; flex:1; background:var(--line); }
:global(.clinical-split) { grid-template-columns:1.2fr .8fr; }
:global(.exam-split), :global(.ai-split) { grid-template-columns:1fr .8fr; }
:global(.lesion-split), :global(.grade-layout) { display:grid; flex:1; grid-template-columns:1fr 1fr; align-items:center; gap:28px; }
:global(.clinical-copy), :global(.point-list), :global(.process-list) { display:flex; flex-direction:column; gap:14px; }
:global(.stat-callout), :global(.caution-panel) { border-left:2px solid var(--accent); padding-left:16px; }
:global(.point), :global(.process-step) { display:grid; grid-template-columns:40px 1fr; gap:12px; border-bottom:1px solid var(--line); padding:12px 0; }
:global(.process-step) { grid-template-columns:48px 1fr; }
:global(.point b), :global(.process-step > span) { color:var(--accent); }
:global(.process-step b), :global(.process-step small) { display:block; }
:global(.exam-figure img) { width:100%; height:275px; object-fit:cover; }
:global(.lesion-list) { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
:global(.lesion-list > div) { display:flex; flex-direction:column; gap:5px; border-top:1px solid var(--line); padding-top:8px; }
:global(.grade-table) { width:100%; border-collapse:collapse; font-size:13px; }
:global(.grade-table th), :global(.grade-table td) { border-bottom:1px solid var(--line); padding:8px; text-align:left; vertical-align:top; }
:global(.grade-table th) { border-bottom:2px solid var(--ink); font-size:11px; text-transform:uppercase; }
:global(.grade-table td:first-child) { color:var(--accent); font-weight:700; }
</style>
