from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

# ==========================================
# PATHS AND BRAND COLORS
# ==========================================

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "nassau_candy_cleaned.csv"

RED = "#A71930"
DARK_RED = "#651020"
GOLD = "#D5A642"
DARK = "#251B1C"
CREAM = "#FFF9ED"


# ==========================================
# DATA LOADING
# ==========================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


# ==========================================
# COLUMN DETECTION
# ==========================================

def find_column(df, names):

    normalized = {
        str(c).lower().replace("_", " ").strip(): c
        for c in df.columns
    }

    for name in names:
        key = name.lower().replace("_", " ").strip()

        if key in normalized:
            return normalized[key]

    return None


# ==========================================
# DATA PREPARATION
# ==========================================

def prepare(df):

    df = df.copy()

    columns = {
        "date": find_column(df, [
            "Order Date", "Date", "Invoice Date"
        ]),

        "sales": find_column(df, [
            "Sales", "Revenue", "Total Sales", "Amount"
        ]),

        "profit": find_column(df, [
            "Profit", "Gross Profit"
        ]),

        "product": find_column(df, [
            "Product Name", "Product", "Item"
        ]),

        "region": find_column(df, [
            "Region", "Sales Region"
        ]),

        "country": find_column(df, [
            "Country", "Market"
        ]),

        "customer": find_column(df, [
            "Customer ID", "Customer Name", "Customer"
        ]),

        "order": find_column(df, [
            "Order ID", "Invoice ID", "Transaction ID"
        ]),

        "quantity": find_column(df, [
            "Quantity", "Units Sold", "Units"
        ]),

        "shipping": find_column(df, [
            "Ship Mode", "Shipping Mode"
        ])
    }

    if columns["sales"] is None:
        raise ValueError("Sales column not found.")

    # Always convert date column into pandas datetime
    date_col = columns["date"]

    if date_col is not None:
        df[date_col] = pd.to_datetime(
            df[date_col],
            errors="coerce"
        )

    # Convert numeric columns
    for key in ["sales", "profit", "quantity"]:

        col = columns[key]

        if col is not None:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

    return columns


# ==========================================
# PREMIUM GRAPH DESIGN
# ==========================================

def chart_layout(fig, title=None):

    fig.update_layout(

        title=dict(
            text=title or "",
            font=dict(
                family="Arial",
                size=21,
                color=DARK_RED
            ),
            x=0.02,
            xanchor="left"
        ),

        template="plotly_white",

        font=dict(
            family="Arial",
            size=14,
            color=DARK
        ),

        height=450,
        autosize=True,

        margin=dict(
            l=90,
            r=40,
            t=85,
            b=90
        ),

        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFCF7",

        showlegend=True,

        legend=dict(
            font=dict(
                size=13,
                color=DARK
            ),
            bgcolor="rgba(255,255,255,0.85)",
            bordercolor="#E8D8BE",
            borderwidth=1
        ),

        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font=dict(
                size=14,
                color=DARK
            ),
            bordercolor=GOLD
        ),

        xaxis=dict(
            showgrid=True,
            showline=True,
            showticklabels=True,
            ticks="outside",
            ticklen=7,
            tickwidth=1.5,
            tickcolor=DARK_RED,

            tickfont=dict(
                family="Arial",
                size=13,
                color=DARK
            ),

            title_font=dict(
                size=15,
                color=DARK_RED
            ),

            gridcolor="#E5DCCF",
            gridwidth=1,
            linecolor="#897A70",
            linewidth=1.5,
            zeroline=False,
            automargin=True
        ),

        yaxis=dict(
            showgrid=True,
            showline=True,
            showticklabels=True,
            ticks="outside",
            ticklen=7,
            tickwidth=1.5,
            tickcolor=DARK_RED,

            tickfont=dict(
                family="Arial",
                size=13,
                color=DARK
            ),

            title_font=dict(
                size=15,
                color=DARK_RED
            ),

            gridcolor="#E5DCCF",
            gridwidth=1,
            linecolor="#897A70",
            linewidth=1.5,
            zeroline=True,
            zerolinecolor="#B8A99A",
            zerolinewidth=1,
            automargin=True
        )
    )

    fig.update_xaxes(
        automargin=True,
        showspikes=True,
        spikecolor=GOLD,
        spikethickness=1
    )

    fig.update_yaxes(
        automargin=True,
        showspikes=True,
        spikecolor=GOLD,
        spikethickness=1
    )

    return fig


# ==========================================
# KPI METRIC CARDS
# ==========================================

def metric(label, value):

    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# GLOBAL FILTERS
# ==========================================

def filters(df, cols):

    result = df.copy()

    with st.sidebar:

        st.markdown("## Global Filters")

        for label, key in [
            ("Region", "region"),
            ("Product", "product"),
            ("Country", "country"),
            ("Shipping", "shipping")
        ]:

            col = cols[key]

            if col is not None:

                options = sorted(
                    result[col].dropna().unique().tolist(),
                    key=str
                )

                selected = st.multiselect(
                    label,
                    options,
                    default=options,
                    key=f"global_{key}"
                )

                result = result[
                    result[col].isin(selected)
                ]

        # ======================================
        # SAFE DATE FILTER
        # ======================================

        date_col = cols["date"]

        if date_col is not None:

            # Convert again to guarantee datetime type
            result[date_col] = pd.to_datetime(
                result[date_col],
                errors="coerce"
            )

            valid = result[date_col].dropna()

            if not valid.empty:

                min_date = valid.min().date()
                max_date = valid.max().date()

                date_range = st.date_input(
                    "Date Range",
                    value=(min_date, max_date),
                    min_value=min_date,
                    max_value=max_date,
                    key="global_date_range"
                )

                if (
                    isinstance(date_range, (tuple, list))
                    and len(date_range) == 2
                ):

                    start_date, end_date = date_range

                    result = result[
                        result[date_col].dt.date.between(
                            start_date,
                            end_date
                        )
                    ]

    return result


# ==========================================
# MAIN DATA FUNCTION
# ==========================================

def get_data():

    df = load_data()

    cols = prepare(df)

    return filters(df, cols), cols