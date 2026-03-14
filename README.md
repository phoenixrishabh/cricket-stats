# 🏏 Cricket Bowling Statistics Analysis

Interactive visualization and analysis of cricket bowling statistics across all formats (Tests, ODIs, T20Is).

## 📁 Files

| File | Description |
|------|-------------|
| `bowling_analysis.py` | Main visualization script |
| `bowling_analysis_interactive.html` | Interactive Plotly visualization (auto-generated) |
| `bowling_overall_figures.csv` | Source data — all bowlers across formats |
| `parse_and_update.py` | Analysis & markdown generation script |
| `create_csv.py` | CSV builder script |
| `top_bowlers_all_time.md` | Top 100 all-time rankings |
| `RISING_STARS.md` | Emerging bowling talents (all countries) |
| `RISING_STARS_FULL_MEMBERS.md` | Rising stars from ICC full member nations |
| `RISING_STARS_ASSOC_MEMBERS.md` | Rising stars from ICC associate/affiliate nations |
| `INDIA_BOWLERS_ACTIVE.md` | All 28 active Indian bowlers (2024+) |
| `INDIA_BOWLERS_ALL_TIME_TOP40.md` | India's top 40 bowlers of all time |

## 🚀 Quick Start

```bash
# Activate virtual environment
source venv/bin/activate

# Run the full analysis and regenerate all markdown files
python parse_and_update.py

# Run the interactive visualization
python bowling_analysis.py

# Open the interactive graph
open bowling_analysis_interactive.html
```

## 📊 Performance Scoring

All bowlers are ranked using a **composite efficiency score** (lower = better):

```
Score = Average × 0.35 + Strike Rate × 0.35 + Economy × 10 × 0.30
```

| Metric | Weight | What it measures |
|--------|--------|-----------------|
| Bowling Average | 35% | Runs conceded per wicket |
| Strike Rate | 35% | Balls bowled per wicket |
| Economy Rate | 30% | Runs conceded per over |

## 🌟 Rising Stars Criteria

- Career started **2017 or later**
- Still **active** (span ends 2024–2026)
- Fewer than **300 wickets**
- Exceptional efficiency metrics

## 🏆 All-Time Top 5

| Rank | Player | Country | Score |
|------|--------|---------|-------|
| 1 | Rashid Khan | AFG | 21.58 |
| 2 | S Lamichhane | NEP | 27.71 |
| 3 | JJ Bumrah | IND | 29.85 |
| 4 | SE Bond | NZ | 30.67 |
| 5 | J Garner | WI | 30.98 |

## 🌟 Rising Stars Top 5 (All Countries)

| Rank | Player | Country | Wickets | Avg | SR |
|------|--------|---------|---------|-----|----|
| 1 | AR Ramjani | UGA | 102 | 10.49 | 13.1 |
| 2 | H Ssenyondo | UGA | 124 | 13.55 | 15.4 |
| 3 | Vraj Patel | KENYA | 86 | 14.15 | 16.0 |
| 4 | Virandeep Singh | MAS | 112 | 13.86 | 15.1 |
| 5 | S Lamichhane | NEP | 265 | 16.53 | 19.7 |

## 🇮🇳 India Highlights

**Active bowlers (2024+):** 28
**Best score:** JJ Bumrah (29.85)
**Most wickets (active):** R Ashwin (765)
**Best economy (active):** R Ashwin (3.38)
**Most wickets all-time:** A Kumble (956)

## 🎯 Interactive Graph Features

- **Scatter plot**: Bowling Average vs Strike Rate, bubble size = wickets
- **Filter by country**: Click legend to show/hide nations; double-click to isolate
- **Hover tooltips**: Full career stats per bowler
- **Elite zone**: Shaded bottom-left region marks the best performers

## 🔧 Adding More Bowlers

Data lives in `bowling_overall_figures.csv`. Add rows in the format:
```
Player (COUNTRY),Span,Matches,Wickets,Average,Economy,StrikeRate,FiveWickets,TenWickets
```
Then re-run `python parse_and_update.py` to regenerate all markdown and rankings.

## 🛠️ Dependencies

```bash
pip install pandas plotly kaleido
```

- Python 3.8+
- pandas
- plotly
- kaleido (for static image export)

## 📝 Data Sources

Statistics compiled from official cricket records across Tests, ODIs, and T20Is (via ESPN Cricinfo).

---

Generated with ❤️ using Claude Code
