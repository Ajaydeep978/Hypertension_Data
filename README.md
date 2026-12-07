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

## Dataset and preprocessing

- `hypertension_dataset_5000 (1).csv` is the original input for the analysis notebook.
- `hypertension_dashboard_data.csv` is the notebook's output. It includes the `Age_Band` column used by the Streamlit dashboard.
- `Hypertension` is the outcome column. The dashboard calculates each percentage by dividing the number of records labelled `Yes` by the total number of records in that group.
- Alcohol consumption was missing in 1,368 records (27.36%). Those records were kept, and their alcohol values were labelled `Not recorded`.
- Age was grouped into three bands: under 40, 40–59, and 60 and over.

## Reproduce the notebook analysis

1. Open `hypertension_analysis(2).ipynb` in Google Colab.
2. In Colab's **Files** panel, upload `hypertension_dataset_5000 (1).csv`.
   Keep the space before `(1)` so the filename matches the notebook.
3. Select **Runtime → Run all** to execute the cells in order.
4. Check that the data-loading cell reports `(5000, 18)` and that the
   family history, physical activity, and BMI charts appear.
5. Confirm that the final code cell prints `Rows exported: 5000`.
   It creates `hypertension_dashboard_data.csv` for the Streamlit app.

## Run the dashboard locally

Open a terminal in the repository folder. Keep `app.py` and `hypertension_dashboard_data.csv` in the same folder.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the Local URL printed in the terminal. Use **Age band** to filter the records and **Compare by** to switch between physical activity and family history.

[Open the live Streamlit dashboard](https://hypertensiondata-bxhf3ynyqpenj4oagwdzu2.streamlit.app/)

## Live dashboard verification

| Selection | Observed result |
| --- | --- |
| All age bands, Physical activity | 5,000 records, 1,750 cases, 35.0% recorded hypertension |
| 60 and over, Physical activity | 1,393 records, 810 cases, 58.1% overall for the selected age band. The chart showed 70.5% for Sedentary and 32.1% for Active. |
| 60 and over, Family history | The chart showed 52.5% without a family history and 68.0% with a family history. |
