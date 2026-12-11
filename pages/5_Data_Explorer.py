import streamlit as st
import pandas as pd
from dashboard_utils import *

st.title("📋 Data Explorer")
st.caption("Explore, search, inspect and download your Nassau Candy dataset.")

# Load filtered dataset
df, c = get_data()

if df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# --------------------------------------------------
# DATASET OVERVIEW
# --------------------------------------------------

st.markdown("### Dataset Overview")

a, b, d = st.columns(3)

with a:
    metric("Total Records", f"{len(df):,}")

with b:
    metric("Total Columns", f"{len(df.columns):,}")

with d:
    metric("Missing Values", f"{df.isna().sum().sum():,}")

st.divider()

# --------------------------------------------------
# SEARCH
# --------------------------------------------------

st.markdown("### Search Dataset")

search = st.text_input(
    "Search across all columns",
    placeholder="Type a product, region, country, date or any keyword..."
)

result = df.copy()

if search.strip():
    mask = result.astype(str).apply(
        lambda col: col.str.contains(
            search.strip(),
            case=False,
            na=False,
            regex=False
        )
    ).any(axis=1)

    result = result[mask]

st.caption(
    f"Displaying **{len(result):,}** of **{len(df):,}** records"
)

# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

st.markdown("### Dataset Records")

st.dataframe(
    result,
    use_container_width=True,
    height=480,
    hide_index=True,
    column_config={
        col: st.column_config.Column(
            label=str(col).replace("_", " ").title()
        )
        for col in result.columns
    }
)

# --------------------------------------------------
# DOWNLOAD
# --------------------------------------------------

st.download_button(
    label="⬇️ Download Filtered CSV",
    data=result.to_csv(index=False).encode("utf-8"),
    file_name="nassau_candy_filtered.csv",
    mime="text/csv",
    use_container_width=True,
    disabled=result.empty
)

st.divider()

# --------------------------------------------------
# DATASET STRUCTURE
# --------------------------------------------------

st.markdown("### Dataset Structure")
st.caption("Technical summary of every column in the dataset.")

structure = pd.DataFrame({
    "Column": df.columns,
    "Data Type": df.dtypes.astype(str).values,
    "Missing Values": df.isna().sum().values,
    "Unique Values": df.nunique().values
})

st.dataframe(
    structure,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Column": st.column_config.TextColumn("Column Name"),
        "Data Type": st.column_config.TextColumn("Data Type"),
        "Missing Values": st.column_config.NumberColumn(
            "Missing Values",
            format="%d"
        ),
        "Unique Values": st.column_config.NumberColumn(
            "Unique Values",
            format="%d"
        )
    }
)