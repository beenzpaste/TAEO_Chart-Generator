# TAEO_Chart-Generator
This repo hosts Python matplotlib script for generating graphs for the Tulsa Economic Indicators Quarterly Report.

Edit the numbers for each chart in the browser and download the result as a PNG — no coding required.

## What's in this repo

- `streamlit_app.py` — the app. This runs the bulk of the graph generation, taking in data to create the formatted figures shown in the economic report.
- `requirements.txt` — contains Python packages needed to run the above script.

## Running it locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

This opens the app at `http://localhost:8501` in your browser.

## Deploying via link
1. App created on [share.streamlit.io](https://share.streamlit.io) via GitHub.
2. Click on [taeo-chart-generator.streamlit.app](https://taeo-chart-generator.streamlit.app/) to run in browser.

## Charts included

1. Migration & talent attraction trends
2. Cost of living vs. national average
3. Wage comparison (Tulsa MSA vs. US)
4. GRP by sector with location quotient
