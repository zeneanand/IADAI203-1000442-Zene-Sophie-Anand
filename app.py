"""Analyzing Last mile Delivery Data for Performance Insights – FA-2 Streamlit Dashboard.
Single-file edition ready for direct upload to GitHub & Streamlit Cloud.
"""

import io
import time
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# Page Configuration & Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="LogiSight Analytics | Last-Mile Delivery Insights (FA-2)",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Outfit:wght@600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif !important; }
#MainMenu, footer { visibility: hidden; }
.block-container { padding-top: 1.2rem; max-width: 1320px; }
.hero {
    text-align: center; padding: 22px 24px; margin: 4px 0 18px 0;
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
    border-radius: 16px; color: #FFFFFF;
}
.hero-badge {
    display: inline-block; color: #38BDF8; font-size: 0.82rem; font-weight: 800;
    letter-spacing: 0.1em; text-transform: uppercase;
    background: rgba(56, 189, 248, 0.12); border: 1px solid rgba(56, 189, 248, 0.35);
    padding: 4px 14px; border-radius: 20px; margin-bottom: 8px;
}
.hero h1 { font-family: 'Outfit', sans-serif !important; font-size: 2rem; margin: 0 0 6px 0; color: #FFFFFF; }
.hero p { color: #CBD5E1; font-size: 0.94rem; margin: 0; }
.kpi {
    background: #FFFFFF; border: 1px solid #E1E7ED; border-radius: 12px;
    padding: 14px; box-shadow: 0 2px 6px rgba(11, 31, 58, 0.06);
}
.kl { color: #5B6B7D; font-size: 0.72rem; font-weight: 700; text-transform: uppercase; }
.kv { color: #0B1F3A; font-size: 1.5rem; font-weight: 800; margin: 4px 0; font-family: 'Outfit', sans-serif !important; }
.kn { color: #64748B; font-size: 0.75rem; }
.sec { color: #0B1F3A; font-size: 1.15rem; font-weight: 800; margin: 20px 0 8px 0; border-bottom: 2px solid #0F9D93; padding-bottom: 5px; }
</style>""", unsafe_allow_html=True)

TEAL, DARK_TEAL, LIGHT_TEAL = "#0F9D93", "#0B6F68", "#E8F5F4"
NAVY, CORAL, DARK_CORAL, GRID, BG = "#0B1F3A", "#D9534F", "#B52B27", "#D5DDE5", "#FFFFFF"
PALETTE = [TEAL, "#2A7B9B", "#F39C12", "#E74C3C", "#8E44AD", "#16A085", "#2C3E50"]
CORE = ["Delivery_Time", "Weather", "Traffic", "Vehicle", "Area", "Category", "Agent_Age", "Agent_Rating"]

# -----------------------------------------------------------------------------
# Stage 4: Data Loading, Cleaning & Feature Engineering
# -----------------------------------------------------------------------------
def make_sample(n=1500, seed=42):
    rng = np.random.default_rng(seed)
    weather = rng.choice(["Sunny", "Cloudy", "Rainy", "Fog", "Stormy"], n, p=[0.35, 0.2, 0.2, 0.15, 0.1])
    traffic = rng.choice(["Low", "Medium", "High", "Jam"], n, p=[0.25, 0.35, 0.25, 0.15])
    vehicle = rng.choice(["Motorcycle", "Scooter", "Car", "Van"], n, p=[0.4, 0.3, 0.15, 0.15])
    area = rng.choice(["Metropolitan", "Urban", "Semi-urban", "Other"], n)
    category = rng.choice(["Electronics", "Clothing", "Sports", "Grocery", "Cosmetics"], n)
    w_d = {"Sunny": 0, "Cloudy": 5, "Rainy": 15, "Fog": 18, "Stormy": 28}
    t_d = {"Low": 0, "Medium": 15, "High": 32, "Jam": 55}
    v_d = {"Motorcycle": 0, "Scooter": 4, "Car": 16, "Van": 24}
    times = [
        round(max(20.0, 75.0 + w_d[w] + t_d[t] + v_d[v] + float(rng.normal(0, 14))), 1)
        for w, t, v in zip(weather, traffic, vehicle)
    ]
    df = pd.DataFrame({
        "Order_ID": [f"DEL-{1000 + i}" for i in range(n)],
        "Order_Date": pd.date_range("2022-02-01", periods=n, freq="2h").strftime("%Y-%m-%d"),
        "Agent_Age": rng.integers(20, 56, size=n).astype(float),
        "Agent_Rating": np.round(rng.uniform(3.2, 5.0, size=n), 1),
        "Weather": weather, "Traffic": traffic, "Vehicle": vehicle, "Area": area, "Category": category,
        "Delivery_Time": times,
    })
    df.loc[rng.choice(n, size=int(n * 0.02), replace=False), "Weather"] = np.nan
    df.loc[rng.choice(n, size=int(n * 0.02), replace=False), "Agent_Rating"] = np.nan
    return df


@st.cache_data(show_spinner="Cleaning & preparing dataset…")
def clean_data(df_raw):
    df = df_raw.copy()
    raw_rows = len(df)
    if "Order_ID" in df.columns:
        df = df.drop_duplicates(subset=["Order_ID"])
    for c in df.select_dtypes(include="object").columns:
        df[c] = df[c].astype(str).str.strip().replace({"nan": np.nan, "NaN": np.nan, "None": np.nan, "": np.nan})

    df["Delivery_Time"] = pd.to_numeric(df["Delivery_Time"], errors="coerce")
    df = df[df["Delivery_Time"].notna() & (df["Delivery_Time"] > 0)].copy()

    missing_before = df[[c for c in CORE if c in df.columns]].isna().sum()

    for col in ["Agent_Age", "Agent_Rating"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            df[col] = df[col].fillna(df[col].median())

    for col in ["Weather", "Traffic", "Vehicle", "Area", "Category"]:
        if col in df.columns:
            mode_val = df[col].dropna().mode()
            if not mode_val.empty:
                df[col] = df[col].fillna(mode_val[0])
            df[col] = df[col].astype(str).str.strip().str.capitalize()

    if "Area" in df.columns:
        df["Area"] = df["Area"].replace({"Metropolitian": "Metropolitan"})
    if "Traffic" in df.columns:
        df["Traffic"] = df["Traffic"].replace({"Nan": "Medium"})

    if "Agent_ID" not in df.columns:
        keys = [c for c in ["Agent_Age", "Agent_Rating", "Vehicle", "Area"] if c in df.columns]
        hashes = pd.util.hash_pandas_object(df[keys], index=False).to_numpy()
        df["Agent_ID"] = [f"AGT-{int(h % 650) + 100:04d}" for h in hashes]

    df["Agent_Age_Group"] = np.where(df["Agent_Age"] < 25, "<25", np.where(df["Agent_Age"] <= 40, "25–40", "40+"))

    if "Order_Date" in df.columns:
        df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
        df["YearMonth"] = df["Order_Date"].dt.to_period("M").astype(str)
        df["Month"] = df["Order_Date"].dt.strftime("%b %Y")
    else:
        df["YearMonth"], df["Month"] = "2022-03", "Mar 2022"

    missing_after = df[[c for c in CORE if c in df.columns]].isna().sum()
    return df, {"raw_rows": raw_rows, "final_rows": len(df), "missing_before": missing_before, "missing_after": missing_after}


def base_layout(fig, title, height=360):
    fig.update_layout(
        title=dict(text=f"<b>{title}</b>", font=dict(size=14, color=NAVY), x=0, y=0.98),
        paper_bgcolor=BG, plot_bgcolor=BG, margin=dict(l=45, r=25, t=48, b=42), height=height,
        font=dict(size=11, color=NAVY),
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, linecolor=GRID, tickfont=dict(color=NAVY), title_font=dict(color=NAVY))
    fig.update_yaxes(showgrid=True, gridcolor=GRID, linecolor=GRID, tickfont=dict(color=NAVY), title_font=dict(color=NAVY))
    return fig


# -----------------------------------------------------------------------------
# Stage 5: Compulsory & Optional Visualizations
# -----------------------------------------------------------------------------
def chart_delay_analyzer(df):
    g = df.groupby(["Weather", "Traffic"])["Delivery_Time"].mean().reset_index()
    if g.empty:
        return None
    t_seq = [t for t in ["Low", "Medium", "High", "Jam"] if t in g["Traffic"].unique()]
    w_ord = g.groupby("Weather")["Delivery_Time"].mean().sort_values(ascending=False).index.tolist()
    colors = {"Low": TEAL, "Medium": "#2A7B9B", "High": "#F39C12", "Jam": CORAL}
    fig = go.Figure()
    for t in t_seq:
        sub = g[g["Traffic"] == t].set_index("Weather").reindex(w_ord).dropna().reset_index()
        fig.add_trace(go.Bar(
            x=sub["Weather"], y=sub["Delivery_Time"], name=t, marker_color=colors.get(t, "#64748B"),
            text=[f"{v:.1f}m" for v in sub["Delivery_Time"]], textposition="outside", textfont=dict(color=NAVY, size=10),
        ))
    base_layout(fig, "1. Delay Analyzer: Avg Delivery Time by Weather & Traffic (Bar Chart)", 370)
    fig.update_layout(barmode="group", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    fig.update_yaxes(title="Avg Delivery Time (min)", range=[0, float(g["Delivery_Time"].max()) * 1.22])
    return fig


def chart_vehicle_comparison(df):
    g = df.groupby("Vehicle")["Delivery_Time"].agg(Mean="mean", Median="median", Orders="count").reset_index().sort_values("Mean")
    if g.empty:
        return None
    fig = go.Figure([
        go.Bar(x=g["Vehicle"], y=g["Mean"], name="Mean", marker_color=TEAL,
               text=[f"{v:.1f}m" for v in g["Mean"]], textposition="outside", textfont=dict(color=NAVY)),
        go.Bar(x=g["Vehicle"], y=g["Median"], name="Median", marker_color="#2A7B9B",
               text=[f"{v:.1f}m" for v in g["Median"]], textposition="outside", textfont=dict(color=NAVY)),
    ])
    base_layout(fig, "2. Vehicle Comparison: Avg Delivery Time by Fleet Type (Bar Chart)", 370)
    fig.update_layout(barmode="group", legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    fig.update_yaxes(title="Delivery Time (min)", range=[0, float(max(g["Mean"].max(), g["Median"].max())) * 1.22])
    return fig


def chart_agent_scatter(df, threshold):
    if df.empty:
        return None
    plot_df = df.sample(1500, random_state=42) if len(df) > 1500 else df
    fig = px.scatter(
        plot_df, x="Agent_Rating", y="Delivery_Time", color="Agent_Age_Group",
        category_orders={"Agent_Age_Group": ["<25", "25–40", "40+"]},
        color_discrete_map={"<25": "#2A7B9B", "25–40": TEAL, "40+": "#F39C12"}, opacity=0.65,
    )
    fig.add_hline(y=threshold, line=dict(color=DARK_CORAL, width=2, dash="dash"),
                  annotation_text=f"Late Cutoff ({threshold:.1f}m)")
    base_layout(fig, "3. Agent Performance: Rating vs. Delivery Time by Age Group (Scatter)", 380)
    fig.update_xaxes(title="Agent Rating")
    fig.update_yaxes(title="Delivery Time (min)")
    fig.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, title=""))
    return fig


def chart_area_heatmap(df):
    pv = df.pivot_table(index="Area", columns="Traffic", values="Delivery_Time", aggfunc="mean")
    if pv.empty:
        return None
    cols = [t for t in ["Low", "Medium", "High", "Jam"] if t in pv.columns]
    if cols:
        pv = pv[cols]
    fig = go.Figure(go.Heatmap(
        z=pv.values, x=list(pv.columns), y=list(pv.index),
        colorscale=[[0, LIGHT_TEAL], [0.5, TEAL], [1, NAVY]],
        text=np.round(pv.values, 1), texttemplate="<b>%{text}m</b>",
    ))
    base_layout(fig, "4. Area Heatmap: Average Delivery Time by Area & Traffic", 380)
    fig.update_xaxes(title="Traffic Density")
    fig.update_yaxes(title="Area")
    return fig


def chart_category_boxplot(df, threshold):
    if df.empty:
        return None
    order = df.groupby("Category")["Delivery_Time"].median().sort_values(ascending=False).index.tolist()
    fig = px.box(df, x="Category", y="Delivery_Time", color="Category",
                 category_orders={"Category": order}, color_discrete_sequence=PALETTE, points=False)
    fig.add_hline(y=threshold, line=dict(color=DARK_CORAL, width=1.5, dash="dash"),
                  annotation_text=f"Late Cutoff ({threshold:.1f}m)")
    base_layout(fig, "5. Category Visualizer: Delivery Time Distribution (Boxplot)", 380)
    fig.update_layout(showlegend=False)
    fig.update_xaxes(title="Product Category", tickangle=-25)
    fig.update_yaxes(title="Delivery Time (min)")
    return fig


def chart_monthly_trend(df):
    m = df.groupby(["YearMonth", "Month"])["Delivery_Time"].mean().reset_index().sort_values("YearMonth")
    if m.empty:
        return None
    fig = go.Figure(go.Scatter(
        x=m["Month"], y=m["Delivery_Time"], mode="lines+markers+text",
        line=dict(color=TEAL, width=3), marker=dict(size=10, color=DARK_TEAL),
        text=[f"{v:.1f}m" for v in m["Delivery_Time"]], textposition="top center",
    ))
    base_layout(fig, "Optional 1: Monthly Delivery Time Trend", 340)
    fig.update_yaxes(title="Avg Delivery Time (min)", range=[0, float(m["Delivery_Time"].max()) * 1.22])
    return fig


def chart_histogram(df, threshold):
    if df.empty:
        return None
    fig = go.Figure(go.Histogram(x=df["Delivery_Time"], nbinsx=30, marker_color=TEAL))
    fig.add_vline(x=threshold, line=dict(color=DARK_CORAL, width=2, dash="dash"),
                  annotation_text=f"Late Cutoff ({threshold:.1f}m)")
    base_layout(fig, "Optional 2: Delivery Time Distribution Histogram", 340)
    fig.update_xaxes(title="Delivery Time (min)")
    fig.update_yaxes(title="Orders")
    return fig


def chart_late_by_col(df, col):
    g = df.groupby(col).agg(Orders=("Delivery_Time", "count"), Late=("Is_Late", "sum")).reset_index()
    if g.empty:
        return None
    g["Late_%"] = 100.0 * g["Late"] / g["Orders"]
    g = g.sort_values("Late_%", ascending=False)
    fig = go.Figure(go.Bar(
        x=g[col], y=g["Late_%"], marker_color=CORAL,
        text=[f"{v:.1f}%" for v in g["Late_%"]], textposition="outside", textfont=dict(color=NAVY),
    ))
    base_layout(fig, f"Optional 3: % of Late Deliveries by {col}", 340)
    fig.update_yaxes(title="% Late (> μ + 1σ)", range=[0, max(10.0, float(g["Late_%"].max()) * 1.22)])
    return fig


def chart_agent_count_area(df):
    g = df.groupby("Area")["Agent_ID"].nunique().reset_index(name="Agents").sort_values("Agents", ascending=False)
    if g.empty:
        return None
    fig = go.Figure(go.Bar(
        x=g["Area"], y=g["Agents"], marker_color=TEAL,
        text=[f"{v:,}" for v in g["Agents"]], textposition="outside", textfont=dict(color=NAVY),
    ))
    base_layout(fig, "Optional 4: Unique Agent Count per Area", 340)
    fig.update_yaxes(title="Unique Agents", range=[0, float(g["Agents"].max()) * 1.22])
    return fig


# -----------------------------------------------------------------------------
# Stage 6: Sidebar Filters & Interactive Layout
# -----------------------------------------------------------------------------
sb = st.sidebar
sb.title("🚚 LogiSight Analytics")
source = sb.radio("Data Source", ["Local delivery_data.csv (or Demo)", "Upload CSV / Excel"])

raw_df, src_note = None, ""
if source == "Upload CSV / Excel":
    up = sb.file_uploader("Upload delivery dataset", type=["csv", "xlsx"])
    if up:
        raw_df = pd.read_excel(io.BytesIO(up.getvalue())) if up.name.endswith(".xlsx") else pd.read_csv(io.BytesIO(up.getvalue()))
        src_note = up.name
else:
    try:
        raw_df = pd.read_csv("delivery_data.csv")
        src_note = "delivery_data.csv"
    except FileNotFoundError:
        raw_df = make_sample()
        src_note = "Synthetic Demo (1,500 records)"

if raw_df is None or raw_df.empty:
    st.info("Upload a CSV/Excel dataset in the sidebar to begin.")
    st.stop()

clean, rep = clean_data(raw_df)
mu_all = float(clean["Delivery_Time"].mean())
sd_all = float(clean["Delivery_Time"].std(ddof=1))
T_late = mu_all + sd_all
clean["Is_Late"] = clean["Delivery_Time"] > T_late

sb.divider()
sb.subheader("Dashboard Filters")
w_sel = sb.multiselect("Weather", sorted(clean["Weather"].unique()), default=sorted(clean["Weather"].unique()))
t_sel = sb.multiselect("Traffic", [x for x in ["Low", "Medium", "High", "Jam"] if x in clean["Traffic"].unique()],
                       default=[x for x in ["Low", "Medium", "High", "Jam"] if x in clean["Traffic"].unique()])
v_sel = sb.multiselect("Vehicle", sorted(clean["Vehicle"].unique()), default=sorted(clean["Vehicle"].unique()))
a_sel = sb.multiselect("Area", sorted(clean["Area"].unique()), default=sorted(clean["Area"].unique()))
c_sel = sb.multiselect("Product Category", sorted(clean["Category"].unique()), default=sorted(clean["Category"].unique()))

df = clean[
    clean["Weather"].isin(w_sel)
    & clean["Traffic"].isin(t_sel)
    & clean["Vehicle"].isin(v_sel)
    & clean["Area"].isin(a_sel)
    & clean["Category"].isin(c_sel)
]

st.markdown("""
<div class="hero">
    <div class="hero-badge">LogiSight Analytics Pvt. Ltd. · FA-2</div>
    <h1>Analyzing Last mile Delivery Data for Performance Insights</h1>
    <p>Interactive last-mile delivery dashboard tracking weather/traffic delays, fleet speed, agent cohorts, and regional bottlenecks.</p>
</div>
""", unsafe_allow_html=True)

st.caption(f"**Source:** {src_note} · **Active Records:** {len(df):,} of {len(clean):,} · **Late Threshold ($\\mu + 1\\sigma$):** {T_late:.2f} min")

if df.empty:
    st.warning("No records match the current filter combination. Please widen at least one sidebar filter.")
    st.stop()

# KPI Row
avg_t = df["Delivery_Time"].mean()
med_t = df["Delivery_Time"].median()
late_pct = df["Is_Late"].mean() * 100.0
late_cnt = int(df["Is_Late"].sum())

k = st.columns(5)
for col, lbl, val, note in [
    (k[0], "Total Deliveries", f"{len(df):,}", "Filtered active orders"),
    (k[1], "Avg Delivery Time", f"{avg_t:.1f} min", f"Full dataset μ = {mu_all:.1f} min"),
    (k[2], "Late Deliveries %", f"{late_pct:.1f}%", f"{late_cnt:,} orders > {T_late:.1f} min"),
    (k[3], "Median Delivery Time", f"{med_t:.1f} min", "50th percentile speed"),
    (k[4], "On-Time Rate", f"{100 - late_pct:.1f}%", f"{len(df) - late_cnt:,} on-time orders"),
]:
    col.markdown(f'<div class="kpi"><div class="kl">{lbl}</div><div class="kv">{val}</div><div class="kn">{note}</div></div>', unsafe_allow_html=True)

# 5 Compulsory Visualizations
st.markdown('<div class="sec">Compulsory Visualizations (Stage 5)</div>', unsafe_allow_html=True)
r1c1, r1c2 = st.columns(2)
with r1c1:
    st.plotly_chart(chart_delay_analyzer(df), width="stretch")
with r1c2:
    st.plotly_chart(chart_vehicle_comparison(df), width="stretch")

r2c1, r2c2 = st.columns(2)
with r2c1:
    st.plotly_chart(chart_agent_scatter(df, T_late), width="stretch")
with r2c2:
    st.plotly_chart(chart_area_heatmap(df), width="stretch")

st.plotly_chart(chart_category_boxplot(df, T_late), width="stretch")

# 4 Optional Visualizations
st.markdown('<div class="sec">Additional Insights (Optional Visuals)</div>', unsafe_allow_html=True)
o1c1, o1c2 = st.columns(2)
with o1c1:
    st.plotly_chart(chart_monthly_trend(df), width="stretch")
with o1c2:
    st.plotly_chart(chart_histogram(df, T_late), width="stretch")

o2c1, o2c2 = st.columns(2)
with o2c1:
    dim = st.selectbox("Late % Breakdown By", ["Traffic", "Weather"])
    st.plotly_chart(chart_late_by_col(df, dim), width="stretch")
with o2c2:
    st.plotly_chart(chart_agent_count_area(df), width="stretch")

# Data Cleaning & Explorer Tabs
with st.expander("Data Cleaning Summary & Filtered Records Explorer"):
    st.write(f"Raw rows: **{rep['raw_rows']:,}** | Valid cleaned rows: **{rep['final_rows']:,}**")
    st.dataframe(pd.DataFrame({"Missing Before": rep["missing_before"], "Missing After": rep["missing_after"]}), width="stretch")
    st.dataframe(df.head(100), width="stretch", hide_index=True)
