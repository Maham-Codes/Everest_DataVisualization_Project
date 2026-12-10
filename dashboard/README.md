# Run the dashboard

Open this folder in VS Code and run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The evidence folder is bundled from adv_update.zip. No notebook execution is needed for this snapshot. The explorer uses aggregated counts by year, season, role and member type, not individual records. Keep this as a local classroom application; sparse aggregate combinations are not guaranteed anonymous. Fixed statistical results are not recalculated by filters. To refresh, regenerate the evidence snapshot from new notebook outputs. Browser accessibility and live Streamlit rendering require manual testing.

## Glacier edition
Run `python -m streamlit run app.py` as before. Main views target desktop screens with compact side-by-side panels; expanded evidence and smaller screens may scroll. The geographic view uses Plotly geographic assets which may require internet access. The notebook's static map requires `basemap` (`python -m pip install basemap`). The header is an original schematic mountain silhouette, not a geographic elevation profile.
