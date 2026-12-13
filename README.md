# The Weekend Lab — Season 01

Ten questions. Ten interactive, reproducible starter models. An invitation to prove our assumptions wrong.

## Start in 30 seconds
Download or clone this repository and open `index.html` in a browser. No installation, account, network or tracking required. Select an experiment, adjust its assumptions and export your scenario as CSV. All output is hypothetical, not collected evidence.

## For developers
Run `node test.js` (Node 18+). `models.js` is the CommonJS calculation module; `experiments.json` contains experiment metadata. The standalone HTML embeds these files' logic and metadata. After modifying them run `python3 sync.py` to update the embedded model and metadata, then run tests. `build.py` is the original metadata generator; editing the JSON directly is preferred.

## For students and researchers
Choose a challenge below. Propose a hypothesis and identify a credible, licensed public dataset or a reproducible synthetic model. Explain selection bias, measurement assumptions and uncertainty. For surveys, recruit consenting adults only, seek institutional ethics guidance where applicable, and never publish identifiable or sensitive individual responses. Do not scrape dating profiles or infer private wealth. Publish aggregate results only, with small groups suppressed where re-identification is possible.

| Experiment | First contribution |
|---|---|
| Gen Z | Randomized age-label vignette protocol |
| Marriage & wealth | Comparable India and South Korea public data dictionary |
| Gender expectations | Neutral questionnaire and age-matched comparison plan |
| Inheritance | Add taxes and stochastic returns |
| PhD | Add country-specific salary paths |
| Agent permissions | Mock policy tests with synthetic requests |
| AI coding | Blinded benchmark with identical task tests |
| Privacy | Map public data requirements to minimal attributes |
| Music | Model recoupment and alternative contracts |
| Connected city | Add correlated detection, latency and false positives |

## Model notes
The initial sliders are invented scenario inputs, not factual estimates. Gen Z is an assumed linear age-label rating effect, not an actual randomized study. Marriage uses p + (1-p)(1-opportunity), a toy same-class matching probability. Gender uses equal-variance normal distribution overlap; it cannot measure actual romantic compatibility. Wealth uses annual compounding plus end-of-year savings. PhD uses gross cumulative earnings, no discounting. Agent output is expected counts, not a security guarantee. Coding is throughput, not quality itself; review time is assumed. Privacy counts disclosure events, not unique data or risk. Music allocates a fixed revenue pot. Connected city assumes independent detections and successful message delivery; not a road-safety result.

## Contribute
Open an issue describing your question, proposed method and acceptance criteria. Fork, make a small change, include tests and a short explanation, and submit a pull request. Credit data and code sources, respect licenses, and ask contributors before publishing their names. See CONTRIBUTING.md.

## Publish
Create a public GitHub repository, upload these files, and enable GitHub Pages from the main branch root. Share the resulting verified Pages URL and repository URL. The HTML alone can also be hosted on any static host. No central data collection exists in this release.