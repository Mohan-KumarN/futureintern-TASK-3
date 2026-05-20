# Marketing Funnel & Conversion Performance

This project analyzes marketing funnel performance to identify where leads drop off and which acquisition channels generate the best conversions and ROAS.

## Project Structure
- `generate_funnel_data.py` — creates the synthetic funnel + channel dataset.
- `analyze_funnel.py` — computes conversion/drop-off metrics and generates charts.
- `marketing_funnel_data.csv` — dataset used for analysis.
- `Marketing_Funnel_Report.md` — generated summary report.
- `assets/` — generated visuals:
  - `funnel_dropoff.png`
  - `stage_dropoffs.png`
  - `channel_conversion.png`
  - `channel_roas.png`

## How to Run
1. Generate data (if needed):
   ```bash
   python generate_funnel_data.py
   ```
2. Run the analysis and generate charts + the report:
   ```bash
   python analyze_funnel.py
   ```

After running `analyze_funnel.py`, updated visuals will appear in `assets/` and a report will be created/updated in `Marketing_Funnel_Report.md`.

## Output
- **Funnel conversion & drop-off insights** (stage-to-stage drop-off visualization)
- **Channel performance** (conversion rate by channel)
- **Financial performance** (ROAS by channel)
- **Actionable recommendations** in `Marketing_Funnel_Report.md`

