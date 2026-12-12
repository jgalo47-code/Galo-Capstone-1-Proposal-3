"""Streamlit dashboard: Classroom Cleanliness Assessment and Decision Support.

Run locally:   streamlit run src/app.py
Streamlit Cloud: set "Main file path" to  src/app.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

from preprocessing import COND, ITEMS, preprocess

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = ROOT / "data" / "processed" / "clean.csv"
FREQ = {"Never": 0, "Rarely": 1, "1–2 times a week": 2, "3–4 times a week": 3}
USE = {"Occasionally": 0, "1–2 times a week": 1, "3–4 times a week": 2, "Every day": 3}
LABELS = {
    "Cond_Floors": "Clean floors", "Cond_Furniture": "Clean furniture",
    "Cond_Board": "Clean boards", "Cond_Trash_Bins": "Trash bins not overflowing",
    "Cond_Environment": "Pleasant environment", "Cond_Windows_Walls": "Clean windows/walls",
    "Waste_Disposal": "Students dispose trash properly", "Waste_Bins_Accessible": "Bins accessible",
    "Waste_Collected": "Garbage collected regularly", "Odor_Free": "No unpleasant odor",
    "Pest_Free": "Pest-free", "Lights_Fans_OK": "Lights/fans working",
    "Floors_Ceilings_OK": "Floors/ceilings in good condition", "Desks_Chairs_Safe": "Desks/chairs safe",
    "Waste_Enough_Bins": "Enough trash bins", "Damage_Reported": "Damage reported/addressed",
}

st.set_page_config(page_title="Classroom Cleanliness Dashboard", layout="wide")


@st.cache_data(show_spinner=False)
def load(file) -> pd.DataFrame:
    """Accepts the Google Forms .xlsx export or an already-cleaned .csv."""
    name = getattr(file, "name", str(file))
    if name.lower().endswith(".csv"):
        return pd.read_csv(file)
    return preprocess(file)


def attention_from_low_share(p: float) -> str:
    return "Immediate attention" if p >= 0.5 else "Monitor" if p >= 0.25 else "Routine upkeep"


# ---------------------------------------------------------------- data input
st.title("Classroom Cleanliness Assessment and Decision Support Dashboard")
st.caption("Agusan del Sur State University · Capstone Project · results are preliminary and show patterns, not causes.")

with st.sidebar:
    st.header("Data")
    up = st.file_uploader("Upload survey export (.xlsx) or cleaned file (.csv)", type=["xlsx", "csv"])

try:
    if up is not None:
        df = load(up)
    elif DEFAULT_CSV.exists():
        df = load(DEFAULT_CSV)
    else:
        st.info("Upload the Google Forms export (.xlsx) in the sidebar to begin.")
        st.stop()
except Exception as e:  # show a readable message instead of a redacted traceback
    st.error(f"Could not read the data file: {type(e).__name__}. Check that it is the survey export with all questions.")
    st.stop()

df = df.copy()
with st.sidebar:
    colleges = sorted(df["College"].dropna().unique())
    pick = st.multiselect("College", colleges, default=colleges)
    st.caption(f"{len(df)} responses loaded.")
df = df[df["College"].isin(pick)]
if df.empty:
    st.warning("No responses match the selected filters.")
    st.stop()

df["Low"] = (df["Overall_Class"] == "Low").astype(int)
cond_cols = COND + ITEMS

tabs = st.tabs(["Overview", "Rankings", "Priority Groups", "Condition Items", "Recommendations"])

# ------------------------------------------------------------------ Overview
with tabs[0]:
    a, b, c, d = st.columns(4)
    a.metric("Responses", len(df))
    b.metric("Average overall rating", f"{df['Overall_Rating'].mean():.2f} / 5")
    c.metric("Rated Low (1–2)", f"{int(df['Low'].sum())} ({df['Low'].mean():.0%})")
    d.metric("Cleaning rarely/never seen", f"{df['Cleaning_Observed'].isin(['Never', 'Rarely']).mean():.0%}")
    l, r = st.columns(2)
    dist = df["Overall_Rating"].value_counts().sort_index().reset_index()
    dist.columns = ["Rating", "Responses"]
    l.plotly_chart(px.bar(dist, x="Rating", y="Responses", title="Overall rating distribution"), width="stretch")
    prob = df["Common_Problem"].value_counts().reset_index()
    prob.columns = ["Problem", "Responses"]
    r.plotly_chart(px.bar(prob, x="Responses", y="Problem", orientation="h", title="Most common problems"), width="stretch")
    by_b = df.groupby("Classroom_Building")["Overall_Rating"].mean().sort_values().reset_index()
    st.plotly_chart(px.bar(by_b, x="Overall_Rating", y="Classroom_Building", orientation="h",
                           title="Average overall rating by building"), width="stretch")

# ------------------------------------------------------------------- Rankings
with tabs[1]:
    rk = (df.groupby("Classroom_Building")
            .agg(Responses=("Low", "size"), Avg_Overall=("Overall_Rating", "mean"), Low_Share=("Low", "mean"))
            .reset_index().sort_values(["Low_Share", "Avg_Overall"], ascending=[False, True]))
    rk["Attention_Level"] = rk["Low_Share"].map(attention_from_low_share)
    rk["Note"] = np.where(rk["Responses"] < 3, "Few responses: tentative", "")
    st.subheader("Buildings/classrooms ranked by share of Low ratings")
    st.dataframe(rk.assign(Avg_Overall=rk.Avg_Overall.round(2), Low_Share=(rk.Low_Share * 100).round(0)),
                 width="stretch", hide_index=True)
    st.caption("Attention level here is a simple rule (Low share ≥ 50% immediate, ≥ 25% monitor). Labels need facility staff review.")

# ------------------------------------------------------------- Priority groups
with tabs[2]:
    k = st.slider("Number of clusters (K)", 2, min(5, max(2, len(df) - 1)), 3)
    X = StandardScaler().fit_transform(
        df[cond_cols].assign(Cleaning=df["Cleaning_Observed"].map(FREQ), Use=df["Usage_Frequency"].map(USE)).fillna(0))
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    df["Cluster"] = km.labels_
    prof = (df.groupby("Cluster").agg(Size=("Low", "size"), Avg_Condition=("Condition_Score", "mean"),
                                      Low_Share=("Low", "mean")).reset_index())
    order = prof["Avg_Condition"].rank(method="first").astype(int)  # 1 = worst
    names = {1: "Immediate attention", 2: "Monitor"}
    prof["Attention_Level"] = [names.get(o, "Routine upkeep") for o in order]
    st.dataframe(prof.round(2), width="stretch", hide_index=True)
    try:
        from sklearn.metrics import davies_bouldin_score, silhouette_score
        s1, s2 = st.columns(2)
        s1.metric("Silhouette score", f"{silhouette_score(X, km.labels_):.2f}")
        s2.metric("Davies-Bouldin index", f"{davies_bouldin_score(X, km.labels_):.2f}")
    except ValueError:
        st.caption("Validation scores need at least 2 non-empty clusters.")
    st.plotly_chart(px.bar(df.groupby("Cluster")[cond_cols].mean().rename(columns=LABELS).T.reset_index().melt(
        id_vars="index", var_name="Cluster", value_name="Avg rating"), x="Avg rating", y="index", color="Cluster",
        barmode="group", orientation="h", title="Average rating per condition by cluster").update_layout(
        yaxis_title="", height=650), width="stretch")
    st.caption("Clustering is at response level because most buildings have few responses. Attention labels are provisional pending staff review.")

# ------------------------------------------------------------ Condition items
with tabs[3]:
    avg = df[cond_cols].mean().rename(index=LABELS).sort_values().reset_index()
    avg.columns = ["Condition", "Average"]
    st.plotly_chart(px.bar(avg, x="Average", y="Condition", orientation="h",
                           title="Average rating per condition (lowest first)"), width="stretch")
    feats = df[COND + ITEMS].assign(Cleaning_Observed=df["Cleaning_Observed"].map(FREQ),
                                    Usage=df["Usage_Frequency"].map(USE)).fillna(0)
    y = df["Overall_Class"]
    if y.nunique() < 2 or y.value_counts().min() < 2:
        st.info("Not enough variety in overall ratings to train a classifier.")
    else:
        dt = DecisionTreeClassifier(max_depth=3, class_weight="balanced", random_state=42).fit(feats, y)
        rf = RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42).fit(feats, y)
        imp = pd.Series(rf.feature_importances_, index=feats.columns).rename(index=LABELS).sort_values().tail(10).reset_index()
        imp.columns = ["Condition", "Importance"]
        st.plotly_chart(px.bar(imp, x="Importance", y="Condition", orientation="h",
                               title="Conditions most associated with overall rating (random forest)"), width="stretch")
        n_splits = int(min(5, y.value_counts().min()))
        if n_splits >= 2:
            cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
            st.caption(f"Decision tree cross-validated accuracy ({n_splits}-fold): "
                       f"{cross_val_score(DecisionTreeClassifier(max_depth=3, class_weight='balanced', random_state=42), feats, y, cv=cv).mean():.2f}"
                       " · small sample, treat as tentative; associations, not causes.")
        with st.expander("Decision tree rules"):
            st.code(export_text(dt, feature_names=[LABELS.get(c, c) for c in feats.columns]))

# -------------------------------------------------------------- Recommendations
with tabs[4]:
    recs = []
    if df["Cond_Trash_Bins"].mean() < 3 or df["Waste_Enough_Bins"].mean() < 3:
        recs.append("Low trash-bin ratings: add trash bins and a collection round.")
    if min(df["Cond_Floors"].mean(), df["Cond_Furniture"].mean(), df["Cond_Board"].mean()) < 3:
        recs.append("Low floor, furniture or board ratings: adjust daily cleaning tasks (sweeping, board wiping).")
    if df["Dirty_Noticed_When"].isin(["During class hours", "After school activities"]).mean() >= 0.5:
        recs.append("Dirt is mostly noticed during class hours or after activities: schedule rounds between classes and after activities.")
    if df["Cleaning_Observed"].isin(["Never", "Rarely"]).mean() >= 0.5:
        recs.append("Cleaning is rarely or never observed: review cleaning schedules and staff assignments.")
    if df[["Pest_Free", "Lights_Fans_OK", "Floors_Ceilings_OK", "Desks_Chairs_Safe", "Damage_Reported"]].mean().min() < 3:
        recs.append("Low facility-condition ratings: refer to maintenance for repair or pest control.")
    if df["Report_Frequency"].eq("Never").mean() >= 0.5:
        recs.append("Most students never report problems: provide an easy reporting channel.")
    st.subheader("Suggested actions (decision support, not automatic decisions)")
    for r_ in recs or ["No rule-based concerns triggered for the current selection."]:
        st.markdown(f"- {r_}")
    st.download_button("Download cleaned data (CSV)", df.drop(columns=["Low"]).to_csv(index=False), "clean_responses.csv")
    st.caption("Final actions remain subject to university evaluation, resources and policy.")
