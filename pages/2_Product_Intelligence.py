import streamlit as st
import plotly.express as px
import pandas as pd
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dashboard_utils import *

# ==========================================
# PAGE TITLE
# ==========================================

st.title("🍫 Product Intelligence")

df, c = get_data()

if not c["product"]:
    st.warning("Product column not found.")
    st.stop()

product = c["product"]
sales = c["sales"]

# ==========================================
# PRODUCT SALES DATA
# ==========================================

data = (
    df.groupby(product, as_index=False)[sales]
    .sum()
    .sort_values(sales, ascending=False)
)

if data.empty:
    st.warning("No product data available.")
    st.stop()

# ==========================================
# KPI METRICS
# ==========================================

st.markdown(
    '<div class="section-heading">Product Performance</div>',
    unsafe_allow_html=True
)

a, b = st.columns(2)

with a:
    metric(
        "Unique Products",
        f"{df[product].nunique():,}"
    )

with b:
    metric(
        "Highest Product Sales",
        f"{data[sales].max():,.2f}"
    )

# ==========================================
# TOP 10 PRODUCTS BY SALES
# ==========================================

st.markdown(
    '<div class="section-heading">Sales Rankings</div>',
    unsafe_allow_html=True
)

top_products = (
    data.head(10)
    .sort_values(sales, ascending=True)
)

fig = px.bar(
    top_products,
    x=sales,
    y=product,
    orientation="h",
    text_auto=".2s"
)

fig.update_traces(
    marker=dict(
        color=RED,
        line=dict(color=GOLD, width=1)
    ),
    textposition="outside",
    hovertemplate=(
        "Product: %{y}<br>"
        "Sales: %{x:,.2f}"
        "<extra></extra>"
    ),
    cliponaxis=False
)

fig.update_xaxes(
    title_text="Total Sales",
    tickformat=",.0f",
    rangemode="tozero"
)

fig.update_yaxes(
    title_text="Product",
    automargin=True
)

render_chart(fig, "Top 10 Products by Sales")

# ==========================================
# TOP PRODUCTS BY PROFIT
# ==========================================

if c["profit"]:

    st.markdown(
        '<div class="section-heading">Profit Rankings</div>',
        unsafe_allow_html=True
    )

    profit_data = (
        df.groupby(product, as_index=False)[c["profit"]]
        .sum()
        .sort_values(c["profit"], ascending=False)
        .head(10)
        .sort_values(c["profit"], ascending=True)
    )

    fig = px.bar(
        profit_data,
        x=c["profit"],
        y=product,
        orientation="h",
        text_auto=".2s"
    )

    fig.update_traces(
        marker=dict(
            color=GOLD,
            line=dict(color=DARK_RED, width=1)
        ),
        textposition="outside",
        hovertemplate=(
            "Product: %{y}<br>"
            "Profit: %{x:,.2f}"
            "<extra></extra>"
        ),
        cliponaxis=False
    )

    fig.update_xaxes(
        title_text="Total Profit",
        tickformat=",.0f",
        rangemode="tozero"
    )

    fig.update_yaxes(
        title_text="Product",
        automargin=True
    )

    render_chart(fig, "Top 10 Products by Profit")

# ==========================================
# PRODUCT PERFORMANCE TABLE
# ==========================================

st.markdown(
    '<div class="section-heading">Product Performance Table</div>',
    unsafe_allow_html=True
)

# Product-level profitability KPIs and contribution shares
agg_spec = {sales: "sum"}
if c.get("profit"):
    agg_spec[c["profit"]] = "sum"
if c.get("quantity"):
    agg_spec[c["quantity"]] = "sum"
if c.get("cost"):
    agg_spec[c["cost"]] = "sum"
table_data = df.groupby(product, as_index=False).agg(agg_spec)
if c.get("profit"):
    table_data["Gross Margin (%)"] = table_data[c["profit"]].div(table_data[sales].where(table_data[sales] != 0)).mul(100)
    total_profit_all = table_data[c["profit"]].sum()
    table_data["Profit Contribution (%)"] = table_data[c["profit"]].div(total_profit_all if total_profit_all else 1).mul(100)
    if c.get("quantity"):
        table_data["Profit per Unit"] = table_data[c["profit"]].div(table_data[c["quantity"]].where(table_data[c["quantity"]] != 0))
total_sales_all = table_data[sales].sum()
table_data["Revenue Contribution (%)"] = table_data[sales].div(total_sales_all if total_sales_all else 1).mul(100)
table_data = table_data.sort_values(sales, ascending=False)

st.dataframe(table_data, use_container_width=True, hide_index=True, column_config={
    product: st.column_config.TextColumn("Product Name", width="large"),
    sales: st.column_config.NumberColumn("Total Sales", format="%,.2f"),
    **({c["profit"]: st.column_config.NumberColumn("Gross Profit", format="%,.2f")} if c.get("profit") else {}),
    **({"Gross Margin (%)": st.column_config.NumberColumn("Gross Margin", format="%.2f%%")} if "Gross Margin (%)" in table_data else {}),
    **({"Profit per Unit": st.column_config.NumberColumn("Profit per Unit", format="%.2f")} if "Profit per Unit" in table_data else {}),
    "Revenue Contribution (%)": st.column_config.NumberColumn("Revenue Contribution", format="%.2f%%"),
    **({"Profit Contribution (%)": st.column_config.NumberColumn("Profit Contribution", format="%.2f%%")} if "Profit Contribution (%)" in table_data else {}),
})

if "Gross Margin (%)" in table_data.columns:
    st.markdown("**Product Margin Leaderboard**")
    margin_rank = table_data.sort_values("Gross Margin (%)", ascending=False)
    best, lowest = st.columns(2)
    with best:
        metric("Highest-Margin Product", f"{margin_rank.iloc[0][product]} · {margin_rank.iloc[0]['Gross Margin (%)']:.2f}%")
    with lowest:
        metric("Lowest-Margin Product", f"{margin_rank.iloc[-1][product]} · {margin_rank.iloc[-1]['Gross Margin (%)']:.2f}%")
    margin_fig = px.bar(margin_rank, x="Gross Margin (%)", y=product, orientation="h", color="Gross Margin (%)", color_continuous_scale=[GOLD, RED])
    render_chart(margin_fig, "Product-Level Gross Margin Leaderboard")

# ==========================================
# PARETO ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-heading">Profit Concentration & Pareto Analysis</div>',
    unsafe_allow_html=True
)


def build_pareto(metric_col, metric_label, color):

    pareto = (
        df.groupby(product, as_index=False)[metric_col]
        .sum()
        .sort_values(metric_col, ascending=False)
        .reset_index(drop=True)
    )

    total = pareto[metric_col].sum()

    if total <= 0:
        st.info(f"No valid {metric_label.lower()} data available.")
        return

    pareto["Cumulative Contribution (%)"] = (
        pareto[metric_col].cumsum() / total * 100
    )

    products_for_80 = int(
        (pareto["Cumulative Contribution (%)"] < 80).sum() + 1
    )

    total_products = len(pareto)
    product_percentage = products_for_80 / total_products * 100

    st.markdown(f"**{metric_label} Pareto Analysis**")

    metric(
        f"Products contributing to 80% of {metric_label.lower()}",
        f"{products_for_80:,} / {total_products:,} ({product_percentage:.1f}%)"
    )

    fig = make_subplots(specs=[[{"secondary_y": True}]])

    fig.add_trace(
        go.Bar(
            x=pareto[product],
            y=pareto[metric_col],
            name=metric_label,
            marker_color=color
        ),
        secondary_y=False
    )

    fig.add_trace(
        go.Scatter(
            x=pareto[product],
            y=pareto["Cumulative Contribution (%)"],
            name="Cumulative Contribution",
            mode="lines+markers",
            line=dict(color=DARK_RED, width=3)
        ),
        secondary_y=True
    )

    fig.add_hline(
        y=80,
        line_dash="dash",
        line_color=GOLD,
        secondary_y=True
    )

    fig.update_yaxes(
        title_text=metric_label,
        secondary_y=False
    )

    fig.update_yaxes(
        title_text="Cumulative Contribution (%)",
        range=[0, 105],
        secondary_y=True
    )

    fig.update_layout(
        title=f"{metric_label} Contribution by Product",
        xaxis_title="Product",
        legend_title="Analysis",
        hovermode="x unified"
    )

    render_chart(fig, f"{metric_label} Pareto Analysis")


# REVENUE PARETO
build_pareto(sales, "Revenue", RED)


# PROFIT PARETO
if c["profit"]:
    build_pareto(c["profit"], "Profit", GOLD)
else:
    st.warning("Profit column not found. Profit Pareto analysis skipped.")

    # ==========================================
# COST VS MARGIN DIAGNOSTICS
# ==========================================

st.markdown(
    '<div class="section-heading">Cost vs Margin Diagnostics</div>',
    unsafe_allow_html=True
)

cost_col = find_column(df, ["Cost"])

if cost_col and c["profit"]:

    diagnostic = (
        df.groupby(product, as_index=False)
        .agg({
            cost_col: "sum",
            sales: "sum",
            c["profit"]: "sum"
        })
    )

    diagnostic["Gross Margin (%)"] = (
        diagnostic[c["profit"]] /
        diagnostic[sales].replace(0, float("nan")) * 100
    )

    diagnostic["Cost per Product"] = diagnostic[cost_col]

    # Identify relatively high-cost, low-margin products
    cost_median = diagnostic[cost_col].median()
    margin_median = diagnostic["Gross Margin (%)"].median()

    diagnostic["Cost Risk"] = diagnostic.apply(
        lambda row: (
            "High Cost / Low Margin"
            if row[cost_col] > cost_median
            and row["Gross Margin (%)"] < margin_median
            else "Other Products"
        ),
        axis=1
    )

    # Scatter plot
    fig = px.scatter(
        diagnostic,
        x=cost_col,
        y=sales,
        size=c["profit"],
        color="Cost Risk",
        hover_name=product,
        hover_data={
            "Gross Margin (%)": ":.2f",
            cost_col: ":,.2f",
            sales: ":,.2f",
            c["profit"]: ":,.2f"
        },
        color_discrete_map={
            "High Cost / Low Margin": RED,
            "Other Products": GOLD
        }
    )

    fig.update_layout(
        xaxis_title="Total Product Cost",
        yaxis_title="Total Product Sales"
    )

    render_chart(fig, "Product Cost vs Sales Analysis")

    # Risk table
    st.markdown("**Products Requiring Cost & Margin Review**")

    risk_products = (
        diagnostic[
            diagnostic["Cost Risk"] == "High Cost / Low Margin"
        ]
        .sort_values("Gross Margin (%)")
    )

    if not risk_products.empty:

        st.dataframe(
            risk_products[
                [
                    product,
                    cost_col,
                    sales,
                    c["profit"],
                    "Gross Margin (%)",
                    "Cost Risk"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success(
            "No products were flagged by the current median-based criteria."
        )

else:
    st.warning(
        "Cost or Gross Profit column was not found. "
        "Cost diagnostics could not be generated."
    )

# ==========================================
# PRODUCT-FACTORY CORRELATION AND LOCATIONS
# ==========================================

st.markdown(
    '<div class="section-heading">Product–Factory Correlation</div>',
    unsafe_allow_html=True
)

factory_mapping_path = Path(__file__).resolve().parents[1] / "reference" / "factory_mapping_template.csv"
factory_mapping = pd.read_csv(factory_mapping_path) if factory_mapping_path.exists() else pd.DataFrame()
required_factory_fields = {"Factory Name", "Latitude", "Longitude"}

if not factory_mapping.empty and required_factory_fields.issubset(factory_mapping.columns):
    if "Product ID" in factory_mapping.columns and "Product ID" in df.columns:
        factory_data = df.merge(factory_mapping, on="Product ID", how="inner", suffixes=("", "_Factory"))
    elif "Product Name" in factory_mapping.columns:
        factory_data = df.merge(factory_mapping, on="Product Name", how="inner", suffixes=("", "_Factory"))
    else:
        factory_data = pd.DataFrame()

    if not factory_data.empty:
        factory_summary = factory_data.groupby("Factory Name", as_index=False).agg(
            **{"Products Mapped": (product, "nunique"), "Total Sales": (sales, "sum"),
               "Total Gross Profit": (c["profit"], "sum") if c.get("profit") else (sales, "sum")}
        )
        st.dataframe(factory_summary, use_container_width=True, hide_index=True)
        locations = factory_data[["Factory Name", "Latitude", "Longitude"]].dropna().drop_duplicates()
        if not locations.empty:
            st.map(locations.rename(columns={"Latitude": "latitude", "Longitude": "longitude"}))
    else:
        st.info("The factory mapping file is present, but no dataset products matched it. Check Product ID or Product Name values.")
else:
    st.info("Factory mapping and coordinates were not included in the supplied dataset. Fill reference/factory_mapping_template.csv with the official mapping to activate factory correlation and the factory location map.")

