# 🌱 GreenLedger

**An LLM-powered carbon footprint tool for small businesses.**

Large companies have sustainability teams. The café down the street doesn't. Most of a small business's emissions are hidden in what it buys — food, packaging, shipping, utilities. GreenLedger turns a business's everyday spending data into a carbon footprint and a short list of cost-aware ways to shrink it.

## How it works

1. **Upload** a CSV of transactions (bank export or bookkeeping export).
2. **Categorize**: Claude reads each messy line item and maps it to a spending category (e.g. `dairy`, `paper_packaging`, `delivery`, `electricity`).
3. **Estimate**: each category is multiplied by a spend-based emission factor (kg CO₂e per $) from the EPA's USEEIO supply-chain factors.
4. **Visualize**: total footprint, top sources, and monthly trend.
5. **Recommend**: Claude suggests swaps with estimated tons saved and monthly cost, ranked by cost per ton avoided.

## Project structure

```
greenledger/
├── data/
│   └── sample_transactions.csv   # fake café transactions for testing
├── src/
│   ├── categorize.py             # Claude-powered transaction categorizer
│   └── emissions.py              # spend-based emissions estimates
├── requirements.txt
└── README.md
```

## Quickstart

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
python src/categorize.py data/sample_transactions.csv
python src/emissions.py data/categorized.csv
```

## Roadmap

**MVP (6 weeks) — cafés only**
- [ ] Week 1: Interview 5–10 Berkeley small businesses; write a one-page spec
- [ ] Week 2: Load EPA USEEIO factors; build category → factor mapping
- [ ] Week 3: Claude categorizer + hand-labeled test set (~200 rows) to measure accuracy
- [ ] Week 4: Emissions calculation + dashboard (Streamlit)
- [ ] Week 5: Recommendation engine with cost per ton avoided
- [ ] Week 6: Pilot with 2–3 businesses; collect feedback

**Later**
- Receipt photo upload (Claude vision)
- More business types (salons, retail, restaurants)
- Chat: "What's my biggest lever with $100/month?"
- California grid electricity factors by utility

## Evaluation

| Metric | Target |
|---|---|
| Categorization accuracy vs. hand labels | ≥ 90% |
| Pilot businesses onboarded | 3+ |
| Recommendations acted on | track per pilot |

## Data sources

- [EPA Supply Chain GHG Emission Factors (USEEIO)](https://www.epa.gov/climateleadership/ghg-emission-factors-hub)
- [EPA eGRID](https://www.epa.gov/egrid) — electricity grid emissions

## Disclaimer

Spend-based estimates are approximations meant to show where emissions likely come from, not audited carbon accounting.

---
Built by Bhuvi Irigi · UC Berkeley Data Science & Economics
