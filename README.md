# Hypertension Data Analysis

This CMP7005 PRAC1 project explores how recorded hypertension varies by age, family history, and physical activity. It also compares body mass index (BMI) between records with and without recorded hypertension.

The dataset contains 5,000 records, including 1,750 with recorded hypertension (35.0%). The notebook documents the data checks, preprocessing decisions, and results. The Streamlit dashboard lets users explore physical activity and family history comparisons by age band.

## Project files

| File | Purpose |
| --- | --- |
| `hypertension_analysis(2).ipynb` | Executed analysis notebook with charts and interpretations |
| `app.py` | Streamlit dashboard |
| `hypertension_dataset_5000 (1).csv` | Original dataset used by the notebook |
| `hypertension_dashboard_data.csv` | Prepared dataset used by the dashboard |
| `requirements.txt` | Python packages required by the dashboard |

## Run the dashboard locally

Open a terminal in the repository folder. Keep `app.py` and `hypertension_dashboard_data.csv` in the same folder.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the Local URL printed in the terminal. Use **Age band** to filter the records and **Compare by** to switch between physical activity and family history.

[Open the live Streamlit dashboard](https://hypertensiondata-bxhf3ynyqpenj4oagwdzu2.streamlit.app/)
