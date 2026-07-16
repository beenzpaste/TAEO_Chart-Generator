# TAEO_Chart-Generator
This repo hosts Python matplotlib script for generating graphs for the Tulsa Economic Indicators Quarterly Report.

It is mainly intended to host an interactive graphics generator via streamlit.app. This allows users to edit data numbers for each chart in a browser and download the result as a PNG with no coding knowledge needed. This is achieved through the `streamlit_app.py` file. However, the original script, `graphics_generator.py`, is also included to provide users the flexibility of editing the graphs in more detail. Those with Python knowledge can download this script to run locally. 

## What's in this repo

- `streamlit_app.py` — the app. This runs the bulk of the graph generation, taking in data to create the formatted figures shown in the economic report.
- `requirements.txt` — contains Python packages needed to run the above script.
- `graphics_generator.py` — a script file intended only for people who would like to run, edit, and save the figures locally. This provides more flexibility for the user to modify the code to their needs. Graphs are saved to an output folder.

## Deploying the streamlit file via link
1. App created on [share.streamlit.io](https://share.streamlit.io) via GitHub.
2. Click on [taeo-chart-generator.streamlit.app](https://taeo-chart-generator.streamlit.app/) to run in browser.

## Charts included

1. Migration & talent attraction trends
2. Cost of living vs. national average
3. Wage comparison (Tulsa MSA vs. US)
4. GRP by sector with location quotient

---

## Running the streamlit file locally
To run the web-based, interactive editor locally:
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

This opens the app at `http://localhost:8501` in your browser.

## Running the original file locally
To run the original file, named `graphics_generator.py`:
1. Download `graphics_generator.py`.
2. Open the file in your IDE/code environment of choice.
3. Download the libraries (matplotlib) as needed. Run in virtual environment as desired.
4. Run the code. The figures are saved to an output folder, which will be created in the working directory if it doesn't already exist.
