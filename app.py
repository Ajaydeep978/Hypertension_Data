from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Hypertension patterns in the dataset")

csv_path = Path(__file__).with_name("hypertension_dashboard_data.csv")
data = pd.read_csv(csv_path)
data["Recorded_HTN"] = data["Hypertension"].eq("Yes")

st.header("Dataset overview")
left, right = st.columns(2)
left.metric("Total records", f"{len(data):,}")
right.metric("Recorded hypertension", f"{data['Recorded_HTN'].mean():.1%}")

st.header("Explore by age band")
age_bands = ["Under 40", "40–59", "60 and over"]
selected_age = st.selectbox("Age band", ["All age bands", *age_bands])

comparisons = {
    "Physical activity": "Physical_Activity",
    "Family history": "Family_History_HTN",
}
comparison = st.selectbox("Compare by", list(comparisons))
column = comparisons[comparison]

filtered = data
if selected_age != "All age bands":
    filtered = data.loc[data["Age_Band"].eq(selected_age)]

summary = (
    filtered.groupby(column, as_index=False)
    .agg(Records=("Recorded_HTN", "size"), Cases=("Recorded_HTN", "sum"))
)
summary["Recorded hypertension (%)"] = 100 * summary["Cases"] / summary["Records"]

fig = px.bar(
    summary,
    x=column,
    y="Recorded hypertension (%)",
    hover_data=["Records", "Cases"],
    labels={column: comparison},
    category_orders={"Physical_Activity": ["Sedentary", "Light", "Moderate", "Active"]},
)
fig.update_yaxes(range=[0, 100], ticksuffix="%")
st.plotly_chart(fig)
st.caption("Percentages describe recorded cases within each selected group.")
