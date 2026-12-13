from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "nassau_candy_cleaned.csv"

RED = "#A71930"
DARK_RED = "#651020"
GOLD = "#D5A642"
DARK = "#251B1C"
CREAM = "#FFF9ED"

PLOTLY_CONFIG = {
    "scrollZoom": True,
    "displayModeBar": True,
    "displaylogo": False,
    "responsive": True,
    "doubleClick": "reset",
    "modeBarButtonsToRemove": ["select2d", "lasso2d"],
}

@st.cache_data
def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
    return pd.read_csv(DATA_PATH)


def find_column(df, names):
    normalized = {str(c).lower().replace("_", " ").strip(): c for c in df.columns}
    for name in names:
        key = name.lower().replace("_", " ").strip()
        if key in normalized:
            return normalized[key]
    return None


def prepare(df):
    df = df.copy()
    columns = {
        "date": find_column(df, ["Order Date", "Date", "Invoice Date"]),
        "sales": find_column(df, ["Sales", "Revenue", "Total Sales", "Amount"]),
        "profit": find_column(df, ["Gross Profit", "Profit"]),
        "cost": find_column(df, ["Cost", "Total Cost"]),
        "product": find_column(df, ["Product Name", "Product", "Item"]),
        "region": find_column(df, ["Region", "Sales Region"]),
        "division": find_column(df, ["Division"]),
        "country": find_column(df, ["Country/Region", "Country", "Market"]),
        "customer": find_column(df, ["Customer ID", "Customer Name", "Customer"]),
        "order": find_column(df, ["Order ID", "Invoice ID", "Transaction ID"]),
        "quantity": find_column(df, ["Units", "Quantity", "Units Sold"]),
        "shipping": find_column(df, ["Ship Mode", "Shipping Mode"]),
    }
    if columns["sales"] is None:
        raise ValueError("Sales column not found in the dataset.")

    if columns["date"]:
        # Source file uses DD-MM-YYYY; dayfirst=True prevents month/day swaps.
        df[columns["date"]] = pd.to_datetime(df[columns["date"]], dayfirst=True, errors="coerce")
    for key in ["sales", "profit", "cost", "quantity"]:
        col = columns[key]
        if col:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    if columns["product"]:
        df[columns["product"]] = (df[columns["product"]].astype(str)
            .str.replace(r"\s*-\s*", " - ", regex=True)
            .str.replace(r"\s+", " ", regex=True).str.strip())
    if columns["division"]:
        df[columns["division"]] = df[columns["division"]].astype(str).str.strip().str.title()

    if columns["profit"] and columns["sales"]:
        df["Gross Margin (%)"] = df[columns["profit"]].div(df[columns["sales"]].where(df[columns["sales"]] != 0)).mul(100)
        columns["margin"] = "Gross Margin (%)"
    else:
        columns["margin"] = None
    if columns["profit"] and columns["quantity"]:
        df["Profit per Unit"] = df[columns["profit"]].div(df[columns["quantity"]].where(df[columns["quantity"]] != 0))
        columns["profit_per_unit"] = "Profit per Unit"
    else:
        columns["profit_per_unit"] = None
    return df, columns


def chart_layout(fig, title=None):
    fig.update_layout(
        title=dict(text=title or "", font=dict(family="Arial", size=21, color=DARK_RED), x=0.02, xanchor="left"),
        template="plotly_white", font=dict(family="Arial", size=14, color=DARK),
        height=450, autosize=True, margin=dict(l=90, r=40, t=85, b=90),
        paper_bgcolor="#FFFFFF", plot_bgcolor="#FFFCF7", showlegend=True,
        legend=dict(font=dict(size=13, color=DARK), bgcolor="rgba(255,255,255,0.85)", bordercolor="#E8D8BE", borderwidth=1),
        hoverlabel=dict(bgcolor="#FFFFFF", font=dict(size=14, color=DARK), bordercolor=GOLD),
        dragmode="zoom",
    )
    fig.update_xaxes(showgrid=True, showline=True, showticklabels=True, ticks="outside", ticklen=7,
        tickwidth=1.5, tickcolor=DARK_RED, tickfont=dict(family="Arial", size=13, color=DARK),
        title_font=dict(size=15, color=DARK_RED), gridcolor="#E5DCCF", gridwidth=1,
        linecolor="#897A70", linewidth=1.5, zeroline=False, automargin=True,
        showspikes=True, spikecolor=GOLD, spikethickness=1)
    fig.update_yaxes(showgrid=True, showline=True, showticklabels=True, ticks="outside", ticklen=7,
        tickwidth=1.5, tickcolor=DARK_RED, tickfont=dict(family="Arial", size=13, color=DARK),
        title_font=dict(size=15, color=DARK_RED), gridcolor="#E5DCCF", gridwidth=1,
        linecolor="#897A70", linewidth=1.5, zeroline=True, zerolinecolor="#B8A99A",
        zerolinewidth=1, automargin=True, showspikes=True, spikecolor=GOLD, spikethickness=1)
    return fig


def render_chart(fig, title=None, **kwargs):
    fig = chart_layout(fig, title)
    config = {**PLOTLY_CONFIG, **kwargs.pop("config", {})}
    st.plotly_chart(fig, use_container_width=True, config=config, **kwargs)


def metric(label, value):
    st.markdown(f"<div class='kpi'><div class='kpi-label'>{label}</div><div class='kpi-value'>{value}</div></div>", unsafe_allow_html=True)


def filters(df, cols):
    result = df.copy()
    with st.sidebar:
        st.markdown("## Global Filters")
        for label, key in [("Division", "division"), ("Region", "region"), ("Country", "country"), ("Shipping", "shipping"), ("Product", "product")]:
            col = cols.get(key)
            if col and col in result.columns:
                options = sorted(result[col].dropna().unique().tolist(), key=str)
                selected = st.multiselect(label, options, default=options, key=f"global_{key}")
                result = result[result[col].isin(selected)]
        product_col = cols.get("product")
        if product_col:
            search = st.text_input("Product Search", placeholder="Type a product name...", key="global_product_search").strip()
            if search:
                result = result[result[product_col].astype(str).str.contains(search, case=False, regex=False, na=False)]
        date_col = cols.get("date")
        if date_col and date_col in result.columns:
            valid = pd.to_datetime(result[date_col], errors="coerce").dropna()
            if not valid.empty:
                lo, hi = valid.min().date(), valid.max().date()
                if lo < hi:
                    selected_dates = st.slider("Order Date Range", min_value=lo, max_value=hi, value=(lo, hi), format="DD/MM/YYYY", key="global_date_range")
                    start_date, end_date = selected_dates
                    parsed = pd.to_datetime(result[date_col], errors="coerce")
                    result = result[parsed.dt.date.between(start_date, end_date)]
                else:
                    st.caption(f"Order date: {lo}")
        margin_col = cols.get("margin")
        if margin_col and margin_col in result.columns:
            threshold = st.slider("Margin Risk Threshold (%)", min_value=0, max_value=100, value=40, step=1, key="global_margin_threshold")
            only_risk = st.checkbox("Show only records below threshold", value=False, key="global_margin_risk_only")
            if only_risk:
                result = result[result[margin_col] < threshold]
                st.caption(f"Showing records with gross margin below {threshold}%.")
    return result


def get_data():
    raw = load_data()
    df, cols = prepare(raw)
    return filters(df, cols), cols
