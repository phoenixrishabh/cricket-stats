# 🏏 Cricket Bowling Statistics Visualization

Interactive visualization and analysis of cricket bowling statistics across all formats.

## 📁 Files

- **`bowling_analysis.py`** - Main visualization script with performance analysis
- **`bowling_analysis_interactive.html`** - Interactive plotly visualization (auto-generated)
- **`top_30_bowlers.md`** - Top 30 rankings with statistics
- **`RISING_STARS.md`** - Analysis of emerging bowling talents
- **`venv/`** - Python virtual environment

## 🚀 Quick Start

```bash
# Activate virtual environment
source venv/bin/activate

# Run the analysis
python bowling_analysis.py

# Open the interactive visualization
open bowling_analysis_interactive.html
```

## 📊 Features

### Interactive Visualization
- **Scatter plot**: Bowling Average vs Strike Rate
- **Color-coded by country**: Click legend to filter countries
- **Bubble size**: Represents total wickets
- **Hover details**: Full stats for each bowler
- **Shaded elite zone**: Bottom-left (best performers)

### Performance Metrics
**Composite Score** based on:
- Bowling Average (35%) - runs per wicket
- Strike Rate (35%) - balls per wicket
- Economy Rate (30%) - runs per over

**Lower score = Better performance**

### Analysis
- **Top 30 Rankings** - Best all-time bowlers
- **Rising Stars** - Current bowlers on path to greatness (<300 wickets, started 2017+)
- **Country Distribution** - Breakdown by nation

## 🎯 How to Use the Interactive Graph

1. **Filter by country**: Click country names in the legend
   - Single click: Hide/show that country
   - Double click: Isolate only that country

2. **Explore bowler details**: Hover over any bubble to see:
   - Full name, country, career span
   - Wickets, Average, Strike Rate, Economy
   - Five-wicket and ten-wicket hauls
   - Performance score

3. **Zoom and pan**: Use mouse to zoom into specific regions

4. **Find elite bowlers**: Look for bubbles in the bottom-left corner
   - Low Average + Low Strike Rate = Most efficient

## 📈 Key Insights

### All-Time Best (Top 5)
1. **Rashid Khan** (AFG) - 27.42
2. **S Lamichhane** (NEP) - 27.71
3. **JJ Bumrah** (IND) - 30.00
4. **SE Bond** (NZ) - 30.67
5. **J Garner** (WI) - 30.98

### Rising Stars (Top 5)
1. **Rizwan Butt** (BHR) - 16.10 avg, 14.1 SR
2. **PW Hasaranga** (SL) - 20.88 avg, 22.3 SR
3. **Arshdeep Singh** (IND) - 20.26 avg, 15.9 SR
4. **Haris Rauf** (PAK) - 23.59 avg, 20.4 SR
5. **BM Scholtz** (NAM) - 19.82 avg, 27.5 SR

## 🔧 Adding More Bowlers

To add bowlers to the dataset:

1. Open `bowling_analysis.py`
2. Find the `data = """..."""` section
3. Add new rows in format: `Player (COUNTRY)|Span|Mat|Inns|Balls|Runs|Wkts|BBI|BBM|Ave|Econ|SR|5w|10w`

Example:
```
New Bowler (IND)|2020-2026|50|60|3000|2000|100|5/25|8/50|20.00|4.00|30.0|5|1
```

4. Run the script again to regenerate visualizations

## 🎨 Customization

### Change minimum wickets threshold
In `bowling_analysis.py`, line ~177:
```python
df_filtered = df[df['Wickets'] >= 250].copy()  # Change 250 to desired minimum
```

### Adjust performance score weights
In `bowling_analysis.py`, line ~179-182:
```python
df_filtered['Performance_Score'] = (
    df_filtered['Average'] * 0.35 +      # Adjust weight
    df_filtered['Strike_Rate'] * 0.35 +  # Adjust weight
    df_filtered['Economy'] * 10 * 0.30   # Adjust weight
)
```

## 📝 Data Sources

Bowling statistics compiled from official cricket records across:
- Test matches
- One Day Internationals (ODIs)
- Twenty20 Internationals (T20Is)

## 🏆 Performance Criteria

**Elite Bowlers**:
- Average < 25
- Strike Rate < 40
- Economy < 4.5

**Rising Stars**:
- Career started 2017 or later
- Still active (span ends 2024-2026)
- Exceptional efficiency metrics
- < 300 total wickets

## 📊 Country Distribution (Top 30)

| Country | Count | Percentage |
|---------|-------|------------|
| WI | 5 | 16.7% |
| SA | 5 | 16.7% |
| AUS | 5 | 16.7% |
| PAK | 5 | 16.7% |
| NZ | 3 | 10.0% |

## 🛠️ Technical Details

**Dependencies**:
- Python 3.8+
- pandas
- plotly
- kaleido (for static image export)

**Performance**:
- Handles 250+ bowlers efficiently
- Interactive graph renders in <2 seconds
- Hover tooltips load instantly

## 📧 Updates

**Version 2.0** (Current)
- Legend-based country filtering
- Format-agnostic performance scoring (removed wicket hauls)
- Rising stars analysis
- Top 30 rankings
- Markdown export

**Version 1.0**
- Initial visualization
- Basic country color-coding
- Dropdown filters

---

Generated with ❤️ using Claude Code
