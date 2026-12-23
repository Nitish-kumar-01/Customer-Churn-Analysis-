"""Interactive Customer Churn Analysis dashboard for NexWave Telecommunications."""

import math
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = Path(__file__).resolve().parent / "telco_churn_cleaned.csv"

TENURE_ORDER = [
    "0-12 months",
    "13-24 months",
    "25-48 months",
    "49-72 months",
]

COLOR_BG = "#0A1F33"
COLOR_CARD = "#0F2A44"
COLOR_BORDER = "#1E4A6E"
COLOR_BLUE = "#4A9FD4"
COLOR_RED = "#E05252"
COLOR_GOLD = "#F5B700"
COLOR_TEXT = "#E8F4FD"
COLOR_MUTED = "#94B8D4"

st.set_page_config(
    page_title="Customer Churn Analysis — NexWave",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    f"""
    <style>
        .block-container {{
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }}
        .brand-header {{
            display: flex;
            align-items: baseline;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.5rem;
            padding-bottom: 0.75rem;
            border-bottom: 1px solid {COLOR_BORDER};
            margin-bottom: 1.25rem;
        }}
        .brand-title {{
            font-size: 1.9rem;
            font-weight: 800;
            letter-spacing: 0.06em;
            color: {COLOR_TEXT};
            margin: 0;
        }}
        .brand-title span {{
            color: {COLOR_BLUE};
        }}
        .brand-sub {{
            font-size: 0.85rem;
            letter-spacing: 0.16em;
            color: {COLOR_MUTED};
            text-transform: uppercase;
            margin: 0;
        }}
        .kpi-card {{
            background: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            padding: 1.1rem 1.2rem;
            text-align: center;
            height: 100%;
            min-height: 106px;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }}
        .kpi-value {{
            font-size: 2rem;
            font-weight: 700;
            color: {COLOR_TEXT};
            line-height: 1.2;
        }}
        .kpi-label {{
            font-size: 0.9rem;
            font-weight: 600;
            margin-top: 0.35rem;
        }}
        .rec-card {{
            background: {COLOR_CARD};
            border: 1px solid {COLOR_BORDER};
            border-radius: 10px;
            padding: 1.25rem;
            height: 100%;
            min-height: 235px;
        }}
        .rec-card h4 {{
            color: {COLOR_GOLD};
            margin: 0 0 0.75rem 0;
            font-size: 1.1rem;
        }}
        .rec-card p {{
            color: {COLOR_TEXT};
            font-size: 0.92rem;
            line-height: 1.5;
            margin-bottom: 0.65rem;
        }}
        .rec-card strong {{
            color: {COLOR_BLUE};
        }}
        .section-note {{
            color: {COLOR_MUTED};
            font-size: 0.85rem;
            margin-top: -0.5rem;
            margin-bottom: 0.75rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    """Load and lightly validate the cleaned telco churn dataset."""
    df = pd.read_csv(path)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    if df["Churn"].dtype == "object":
        df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
    df = df.dropna(subset=["TotalCharges", "Churn"]).copy()
    df["Churn"] = df["Churn"].astype(int)
    df["ChurnLabel"] = df["Churn"].map({0: "Retained", 1: "Churned"})
    df["tenure_group"] = pd.Categorical(
        df["tenure_group"], categories=TENURE_ORDER, ordered=True
    )
    return df


def style_figure(fig, height: int = 360):
    """Apply consistent dark NexWave styling to a Plotly figure."""
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=COLOR_TEXT, family="sans-serif"),
        margin=dict(l=16, r=24, t=48, b=16),
        legend=dict(orientation="h", yanchor="bottom", y=-0.22, xanchor="center", x=0.5),
    )
    fig.update_xaxes(gridcolor="rgba(148,184,212,0.15)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(148,184,212,0.15)", zeroline=False)
    return fig


def format_currency_short(amount: float) -> str:
    if amount >= 1_000_000:
        return f"${amount / 1_000_000:.2f}M"
    if amount >= 1_000:
        return f"${amount / 1_000:.2f}K"
    return f"${amount:,.2f}"


if not DATA_PATH.exists():
    st.error(f"Dataset not found at `{DATA_PATH.name}`. Please keep it beside `app.py`.")
    st.stop()

df = load_data(str(DATA_PATH))

# Sidebar filters
with st.sidebar:
    st.markdown("### Filters")
    contract_opts = sorted(df["Contract"].unique().tolist())
    selected_contracts = st.multiselect(
        "Contract Type", options=contract_opts, default=contract_opts
    )

    payment_opts = sorted(df["PaymentMethod"].unique().tolist())
    selected_payments = st.multiselect(
        "Payment Method", options=payment_opts, default=payment_opts
    )

    internet_opts = sorted(df["InternetService"].unique().tolist())
    selected_internet = st.multiselect(
        "Internet Service", options=internet_opts, default=internet_opts
    )

    selected_tenure = st.multiselect(
        "Tenure Group", options=TENURE_ORDER, default=TENURE_ORDER
    )

    min_charge = float(math.floor(df["MonthlyCharges"].min()))
    max_charge = float(math.ceil(df["MonthlyCharges"].max()))
    charge_range = st.slider(
        "Monthly Charges ($)",
        min_value=min_charge,
        max_value=max_charge,
        value=(min_charge, max_charge),
        step=1.0,
    )

    st.divider()
    st.caption("Author: **Nitish**")
    st.caption(f"Dataset: IBM Telco Customer Churn ({len(df):,} cleaned records)")

filtered = df[
    df["Contract"].isin(selected_contracts)
    & df["PaymentMethod"].isin(selected_payments)
    & df["InternetService"].isin(selected_internet)
    & df["tenure_group"].astype(str).isin(selected_tenure)
    & df["MonthlyCharges"].between(charge_range[0], charge_range[1])
].copy()

# Header
st.markdown(
    """
    <div class="brand-header">
        <div>
            <p class="brand-title">NEX<span>WAVE</span></p>
            <p class="brand-sub">Telecommunications · Customer Churn Analysis</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if filtered.empty:
    st.warning("No customers match the current filter selection. Adjust the filters in the sidebar.")
    st.stop()

# KPI calculations
total_customers = len(filtered)
churned_customers = int(filtered["Churn"].sum())
retained_customers = total_customers - churned_customers
churn_rate = (churned_customers / total_customers) * 100
rev_at_risk = float(filtered.loc[filtered["Churn"] == 1, "MonthlyCharges"].sum())
avg_tenure_churned = (
    float(filtered.loc[filtered["Churn"] == 1, "tenure"].mean())
    if churned_customers > 0
    else None
)

k1, k2, k3, k4 = st.columns(4)
kpi_items = [
    (k1, f"{total_customers:,}", "Total Customers", COLOR_TEXT),
    (k2, f"{churn_rate:.2f}%", "Churn Rate", COLOR_RED),
    (k3, f"{churned_customers:,}", "Churned Customers", COLOR_RED),
    (k4, format_currency_short(rev_at_risk), "Monthly Revenue at Risk", COLOR_GOLD),
]
for col, value, label, label_color in kpi_items:
    with col:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-value">{value}</div>
                <div class="kpi-label" style="color:{label_color};">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.write("")

# Dashboard Tabs
tab_exec, tab_seg, tab_rec = st.tabs(
    ["Executive Summary", "Customer Segments", "Recommendations & Data"]
)

with tab_exec:
    c1, c2 = st.columns(2)

    with c1:
        contract_summary = (
            filtered.groupby("Contract", as_index=False)["Churn"]
            .agg(total="count", churned="sum", churn_rate="mean")
            .assign(
                churn_rate=lambda d: (d["churn_rate"] * 100).round(2),
                rate_label=lambda d: d["churn_rate"].map(lambda v: f"{v:.2f}%"),
            )
            .sort_values("churn_rate", ascending=True)
        )
        fig_contract = px.bar(
            contract_summary,
            x="churn_rate",
            y="Contract",
            orientation="h",
            text="rate_label",
            hover_data={"total": True, "churned": True, "rate_label": False},
            title="Churn Rate by Contract Type",
            labels={"churn_rate": "Churn Rate (%)", "Contract": ""},
            color_discrete_sequence=[COLOR_BLUE],
        )
        fig_contract.update_traces(textposition="outside", cliponaxis=False)
        fig_contract.update_xaxes(range=[0, max(55, float(contract_summary["churn_rate"].max()) * 1.2)])
        st.plotly_chart(style_figure(fig_contract, 350), use_container_width=True)

    with c2:
        dist_df = pd.DataFrame(
            {
                "Status": ["Retained", "Churned"],
                "Customers": [retained_customers, churned_customers],
            }
        )
        fig_donut = px.pie(
            dist_df,
            names="Status",
            values="Customers",
            hole=0.58,
            title="Churned vs Retained",
            color="Status",
            color_discrete_map={"Retained": COLOR_BLUE, "Churned": COLOR_RED},
        )
        fig_donut.update_traces(
            textinfo="percent+value",
            textfont_size=13,
            sort=False,
        )
        st.plotly_chart(style_figure(fig_donut, 350), use_container_width=True)

    isp_summary = (
        filtered.assign(
            churned_charges=np.where(filtered["Churn"] == 1, filtered["MonthlyCharges"], 0.0)
        )
        .groupby("InternetService", as_index=False)
        .agg(
            total=("Churn", "count"),
            churned=("Churn", "sum"),
            churn_rate=("Churn", "mean"),
            revenue_lost=("churned_charges", "sum"),
        )
        .assign(
            churn_rate=lambda d: (d["churn_rate"] * 100).round(2),
            revenue_lost=lambda d: d["revenue_lost"].round(2),
            rev_label=lambda d: d["revenue_lost"].map(lambda v: f"${v:,.2f}"),
        )
        .sort_values("revenue_lost", ascending=True)
    )
    fig_isp = px.bar(
        isp_summary,
        x="revenue_lost",
        y="InternetService",
        orientation="h",
        text="rev_label",
        hover_data={"total": True, "churned": True, "churn_rate": ":.2f", "rev_label": False},
        title="Monthly Revenue Lost to Churn by Internet Service",
        labels={"revenue_lost": "Monthly Revenue Lost ($)", "InternetService": ""},
        color_discrete_sequence=[COLOR_GOLD],
    )
    fig_isp.update_traces(textposition="outside", cliponaxis=False)
    max_rev = float(isp_summary["revenue_lost"].max()) if not isp_summary.empty else 1.0
    fig_isp.update_xaxes(range=[0, max(100.0, max_rev * 1.2)])
    st.plotly_chart(style_figure(fig_isp, 300), use_container_width=True)

with tab_seg:
    s1, s2 = st.columns(2)

    with s1:
        pay_summary = (
            filtered.groupby("PaymentMethod", as_index=False)["Churn"]
            .agg(total="count", churned="sum", churn_rate="mean")
            .assign(
                churn_rate=lambda d: (d["churn_rate"] * 100).round(2),
                rate_label=lambda d: d["churn_rate"].map(lambda v: f"{v:.2f}%"),
            )
            .sort_values("churn_rate", ascending=True)
        )
        fig_pay = px.bar(
            pay_summary,
            x="churn_rate",
            y="PaymentMethod",
            orientation="h",
            text="rate_label",
            hover_data={"total": True, "churned": True, "rate_label": False},
            title="Churn Rate by Payment Method",
            labels={"churn_rate": "Churn Rate (%)", "PaymentMethod": ""},
            color_discrete_sequence=[COLOR_BLUE],
        )
        fig_pay.update_traces(textposition="outside", cliponaxis=False)
        fig_pay.update_xaxes(range=[0, max(55, float(pay_summary["churn_rate"].max()) * 1.22)])
        st.plotly_chart(style_figure(fig_pay, 340), use_container_width=True)

        tenure_summary = (
            filtered.groupby("tenure_group", observed=True, as_index=False)["Churn"]
            .agg(total="count", churned="sum", churn_rate="mean")
            .assign(
                churn_rate=lambda d: (d["churn_rate"] * 100).round(2),
                rate_label=lambda d: d["churn_rate"].map(lambda v: f"{v:.2f}%"),
            )
        )
        fig_tenure = px.bar(
            tenure_summary,
            x="churn_rate",
            y="tenure_group",
            orientation="h",
            text="rate_label",
            title="Churn Rate by Tenure Group",
            labels={"churn_rate": "Churn Rate (%)", "tenure_group": ""},
            category_orders={"tenure_group": TENURE_ORDER},
            color_discrete_sequence=[COLOR_BLUE],
        )
        fig_tenure.update_traces(textposition="outside", cliponaxis=False)
        fig_tenure.update_xaxes(range=[0, max(55, float(tenure_summary["churn_rate"].max()) * 1.22)])
        st.plotly_chart(style_figure(fig_tenure, 320), use_container_width=True)

    with s2:
        avg_charge_df = (
            filtered.groupby("ChurnLabel", as_index=False)["MonthlyCharges"]
            .mean()
            .assign(
                MonthlyCharges=lambda d: d["MonthlyCharges"].round(2),
                charge_label=lambda d: d["MonthlyCharges"].map(lambda v: f"${v:.2f}"),
            )
        )
        fig_avg = px.bar(
            avg_charge_df,
            x="ChurnLabel",
            y="MonthlyCharges",
            text="charge_label",
            hover_data={"charge_label": False},
            title="Avg Monthly Charges: Churned vs Retained",
            labels={"ChurnLabel": "Customer Status", "MonthlyCharges": "Avg Monthly Charges ($)"},
            color="ChurnLabel",
            color_discrete_map={"Retained": COLOR_BLUE, "Churned": COLOR_RED},
            category_orders={"ChurnLabel": ["Churned", "Retained"]},
        )
        fig_avg.update_traces(textposition="outside", cliponaxis=False)
        fig_avg.update_layout(showlegend=False)
        max_mc = float(avg_charge_df["MonthlyCharges"].max()) if not avg_charge_df.empty else 1.0
        fig_avg.update_yaxes(range=[0, max(90.0, max_mc * 1.22)])
        st.plotly_chart(style_figure(fig_avg, 340), use_container_width=True)

        fig_hist = px.histogram(
            filtered,
            x="MonthlyCharges",
            color="ChurnLabel",
            nbins=30,
            barmode="overlay",
            opacity=0.65,
            title="Monthly Charges Distribution by Churn Status",
            labels={"MonthlyCharges": "Monthly Charges ($)", "ChurnLabel": "Status"},
            color_discrete_map={"Retained": COLOR_BLUE, "Churned": COLOR_RED},
            category_orders={"ChurnLabel": ["Retained", "Churned"]},
        )
        st.plotly_chart(style_figure(fig_hist, 320), use_container_width=True)

    with st.expander("Correlation Heatmap (Numeric Features)", expanded=False):
        corr_cols = ["tenure", "MonthlyCharges", "TotalCharges", "Churn"]
        corr_matrix = filtered[corr_cols].corr().round(2)
        if corr_matrix.isna().all().all():
            st.info("Not enough variation in the filtered data to compute correlations.")
        else:
            fig_corr = px.imshow(
                corr_matrix.replace([np.inf, -np.inf], np.nan),
                text_auto=".2f",
                color_continuous_scale="RdYlGn",
                zmin=-1,
                zmax=1,
                aspect="auto",
                title="Correlation Matrix",
            )
            st.plotly_chart(style_figure(fig_corr, 360), use_container_width=True)

with tab_rec:
    st.markdown("### Data-Driven Retention Recommendations")
    st.markdown(
        '<p class="section-note">Metrics below update dynamically based on your sidebar filters.</p>',
        unsafe_allow_html=True,
    )

    def segment_rate(mask: pd.Series):
        sub = filtered[mask]
        if sub.empty:
            return None, 0, 0.0
        return (
            float(sub["Churn"].mean() * 100),
            len(sub),
            float(sub.loc[sub["Churn"] == 1, "MonthlyCharges"].sum()),
        )

    mtm_rate, mtm_n, _ = segment_rate(filtered["Contract"] == "Month-to-month")
    two_rate, _, _ = segment_rate(filtered["Contract"] == "Two year")
    early_rate, _, early_rev = segment_rate(filtered["tenure_group"].astype(str) == "0-12 months")
    ec_rate, ec_n, _ = segment_rate(filtered["PaymentMethod"] == "Electronic check")

    mtm_text = (
        f"Month-to-month churn is {mtm_rate:.2f}% ({mtm_n:,} customers)"
        + (f" vs {two_rate:.2f}% on two-year contracts." if two_rate is not None else ".")
        if mtm_rate is not None
        else "No month-to-month customers in current filter selection."
    )
    early_text = (
        f"{early_rate:.2f}% of 0–12 month customers churn, putting {format_currency_short(early_rev)} in monthly revenue at risk."
        if early_rate is not None
        else "No 0–12 month customers in current filter selection."
    )
    ec_text = (
        f"Electronic check users churn at {ec_rate:.2f}% ({ec_n:,} customers in view)."
        if ec_rate is not None
        else "No electronic check users in current filter selection."
    )

    r1, r2, r3 = st.columns(3)
    with r1:
        st.markdown(
            f"""
            <div class="rec-card">
                <h4>1. Convert Month-to-Month Users</h4>
                <p><strong>Finding:</strong> {mtm_text}</p>
                <p><strong>Action:</strong> Offer a 10% discount to month-to-month customers who switch to annual contracts.</p>
                <p><strong>Impact:</strong> Locks in revenue and targets the highest-volume churn segment.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with r2:
        st.markdown(
            f"""
            <div class="rec-card">
                <h4>2. Intervene at Month 6</h4>
                <p><strong>Finding:</strong> {early_text}</p>
                <p><strong>Action:</strong> Trigger proactive outreach at the 6-month mark — service check-in, loyalty perk, or targeted offer.</p>
                <p><strong>Impact:</strong> Focuses retention effort on the highest-risk onboarding window.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with r3:
        st.markdown(
            f"""
            <div class="rec-card">
                <h4>3. Auto-Pay Incentive Program</h4>
                <p><strong>Finding:</strong> {ec_text}</p>
                <p><strong>Action:</strong> Offer one free month or bill credit to customers moving from electronic check to automatic payments.</p>
                <p><strong>Impact:</strong> Shifts high-risk manual payers toward lower-churn payment methods.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("Filtered Churn Rate", f"{churn_rate:.2f}%")
    with m2:
        st.metric("Monthly Revenue at Risk", f"${rev_at_risk:,.2f}")
    with m3:
        tenure_metric = (
            f"{avg_tenure_churned:.2f}" if avg_tenure_churned is not None else "N/A"
        )
        st.metric("Avg Months Before Churn", tenure_metric)

    st.divider()
    st.markdown("### High-Value Churned Customers (Month-to-Month, Monthly Charges > $70)")
    high_value = (
        filtered[
            (filtered["Churn"] == 1)
            & (filtered["MonthlyCharges"] > 70)
            & (filtered["Contract"] == "Month-to-month")
        ][["customerID", "Contract", "PaymentMethod", "InternetService", "MonthlyCharges", "tenure", "tenure_group"]]
        .sort_values("MonthlyCharges", ascending=False)
        .head(25)
    )
    st.dataframe(high_value, use_container_width=True, hide_index=True)

    csv_bytes = filtered.drop(columns=["ChurnLabel"]).to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Dataset (CSV)",
        data=csv_bytes,
        file_name="telco_churn_filtered.csv",
        mime="text/csv",
    )
