from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Hypertension Patterns", layout="wide")

AGE_BANDS = ["Under 40", "40–59", "60 and over"]
ACTIVITY_LEVELS = ["Sedentary", "Light", "Moderate", "Active"]
COMPARISONS = {
    "Physical activity": ("Physical_Activity", ACTIVITY_LEVELS),
    "Family history": ("Family_History_HTN", ["No", "Yes"]),
}


@st.cache_data
def load_data(path):
    data = pd.read_csv(path)
    data["Recorded_HTN"] = data["Hypertension"].eq("Yes")
    return data


csv_path = Path(__file__).with_name("hypertension_dashboard_data.csv")

if not csv_path.is_file():
    st.error(f"Missing data file: {csv_path.name}. Place it next to app.py.")
    st.stop()

data = load_data(csv_path)

st.title("Hypertension patterns")
st.write(
    "Explore recorded hypertension by age, physical activity, and family history."
)
st.caption(
    f"Full dataset · {len(data):,} records · "
    f"{data['Recorded_HTN'].mean():.1%} recorded hypertension"
)

st.subheader("Age distribution")
age_counts = data["Age_Band"].value_counts()
age_breakdown = " · ".join(
    f"{band}: {age_counts.get(band, 0):,}"
    for band in AGE_BANDS
)
st.write(age_breakdown)

st.header("Explore the dataset")
age_control, comparison_control = st.columns(2)
selected_age = age_control.selectbox("Age band", ["All age bands", *AGE_BANDS])
comparison = comparison_control.selectbox("Compare by", list(COMPARISONS))
column, category_order = COMPARISONS[comparison]

filtered = data
if selected_age != "All age bands":
    filtered = data.loc[data["Age_Band"].eq(selected_age)]

if filtered.empty:
    st.info("No records match the selected age band.")
    st.stop()

records, cases, percentage = st.columns(3)
records.metric("Records in selection", f"{len(filtered):,}")
cases.metric("Recorded cases", f"{filtered['Recorded_HTN'].sum():,}")
percentage.metric("Recorded hypertension", f"{filtered['Recorded_HTN'].mean():.1%}")

summary = (
    filtered.groupby(column, as_index=False)
    .agg(
        Records=("Recorded_HTN", "size"),
        Cases=("Recorded_HTN", "sum"),
    )
)
summary["Percentage"] = 100 * summary["Cases"] / summary["Records"]
summary["Percentage label"] = summary["Percentage"].map("{:.1f}%".format)

st.subheader(f"Recorded hypertension by {comparison.lower()}")

fig = px.bar(
    summary,
    x=column,
    y="Percentage",
    text="Percentage label",
    custom_data=["Cases", "Records"],
    category_orders={column: category_order},
    labels={column: comparison, "Percentage": "Recorded hypertension"},
    color_discrete_sequence=["#159A9C"],
)

fig.update_traces(
    textposition="auto",
    cliponaxis=False,
    hovertemplate=(
        "<b>%{x}</b><br>"
        "Recorded hypertension: %{y:.2f}%<br>"
        "Cases: %{customdata[0]:,}<br>"
        "Records: %{customdata[1]:,}<extra></extra>"
    ),
)

fig.update_yaxes(range=[0, 100], dtick=20, ticksuffix="%")
fig.update_layout(
    height=400,
    bargap=0.42,
    margin=dict(l=10, r=20, t=25, b=10),
)

st.plotly_chart(fig)
st.caption(
    "Each bar shows recorded cases as a percentage of records in that group. "
    "These comparisons describe associations in the dataset."
)

with st.expander("Interpreting the dashboard"):
    st.markdown(
        f"""
        - The age distribution describes the full dataset of {len(data):,} records.
        - The summary cards describe the current age selection.
        - Hover over a bar to see the number of recorded cases and the total
          number of records used to calculate that percentage.

        These figures describe group differences. Establishing what caused
        those differences would require further analysis.
        """
    )
