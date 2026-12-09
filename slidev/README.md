# Diabetic Retinopathy Grading

Slidev conversion of the supplied 30-slide presentation. The deck compares three study approaches, carries over the useful figures, and keeps citations on the slides and in a final references slide.

## Run

```sh
npm install
npm run dev
```

Open `slidev.md` to load the deck. Edit slide content in the section files under `helper/`. Local figures live in `public/images/`, Global styles are in `slidev.md`; section-specific styles live in each helper file.

The opening context uses the IDF Diabetes Atlas 2025 projection (589 million adults with diabetes in 2024, projected to 853 million by 2050). The one-in-three retinopathy estimate is qualified to people with diabetes over 40. Study performance values are labeled as reported by the cited papers.

## GitHub Pages

The workflow in `.github/workflows/deploy.yml` builds and deploys the slides when changes reach `main`. The public site URL will be `https://<owner>.github.io/<repository>/`.
