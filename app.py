
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# STREAMLIT PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Clothing Brand Sales Dashboard",
    page_icon="👕",
    layout="wide"
)

st.title("👕 Clothing Brand Sales Dashboard")
st.write("Sales Analysis using Python, Pandas and Streamlit")

st.divider()

# -----------------------------------
# LOAD DATASET
# -----------------------------------

st.sidebar.header("Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload your clothing CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Required columns
    required_columns = [
        "Brand", "Product", "Category",
        "Gender", "Price", "Quantity",
        "Rating", "City"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Missing columns: {missing_columns}")
        st.stop()

    # Convert numeric columns
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

    df = df.dropna(subset=["Price", "Quantity", "Rating"])

    # -----------------------------------
    # TASK 1: DISPLAY DATASET
    # -----------------------------------

    st.header("Task 1: Complete Dataset")

    st.subheader("Complete Clothing Brand Dataset")
    st.dataframe(df, use_container_width=True)

    st.subheader("First 5 Rows")
    st.dataframe(df.head(), use_container_width=True)

    st.divider()

    # -----------------------------------
    # TASK 2: TOTAL SALES REVENUE
    # -----------------------------------

    st.header("Task 2: Total Sales Revenue")

    # Revenue = Price * Quantity
    df["Revenue"] = df["Price"] * df["Quantity"]

    total_revenue = df["Revenue"].sum()

    st.metric(
        label="Total Sales Revenue",
        value=f"₹{total_revenue:,.2f}"
    )

    st.subheader("Dataset with Revenue Column")
    st.dataframe(df, use_container_width=True)

    st.divider()

    # -----------------------------------
    # TASK 3: HIGHEST REVENUE BRAND
    # -----------------------------------

    st.header("Task 3: Highest Revenue Brand")

    brand_revenue = (
        df.groupby("Brand")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_brand = brand_revenue.idxmax()
    highest_revenue = brand_revenue.max()

    st.metric(
        label="Highest Revenue Brand",
        value=highest_brand,
        delta=f"Revenue: ₹{highest_revenue:,.2f}"
    )

    st.subheader("Brand-wise Revenue")
    st.dataframe(
        brand_revenue.reset_index(),
        use_container_width=True
    )

    st.divider()

    # -----------------------------------
    # TASK 4: AVERAGE ANALYSIS
    # -----------------------------------

    st.header("Task 4: Average Analysis")

    average_price = df["Price"].mean()
    average_rating = df["Rating"].mean()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="Average Product Price",
            value=f"₹{average_price:,.2f}"
        )

    with col2:
        st.metric(
            label="Average Customer Rating",
            value=f"{average_rating:.2f} / 5"
        )

    st.divider()

    # -----------------------------------
    # TASK 5: CATEGORY-WISE PRODUCT COUNT
    # -----------------------------------

    st.header("Task 5: Category-wise Product Count")

    category_count = df["Category"].value_counts()

    category_table = category_count.reset_index()
    category_table.columns = ["Category", "Product Count"]

    st.dataframe(
        category_table,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------
    # TASK 6: PRODUCT FILTERING
    # -----------------------------------

    st.header("Task 6: Products Above ₹2,000")

    filtered_df = df[df["Price"] > 2000]

    st.write(
        f"Total products above ₹2,000: {len(filtered_df)}"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    st.divider()

    # -----------------------------------
    # TASK 7: BRAND-WISE REVENUE CHART
    # -----------------------------------

    st.header("Task 7: Interactive Brand-wise Revenue Chart")

    fig, ax = plt.subplots(figsize=(10, 5))

    brand_revenue.sort_values().plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Brand-wise Total Sales Revenue")
    ax.set_xlabel("Clothing Brand")
    ax.set_ylabel("Total Revenue (₹)")
    ax.tick_params(axis="x", rotation=45)

    fig.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    st.success("All 7 tasks completed successfully!")

else:

    st.info("Please upload clothing_brand_sales.csv using the sidebar.")
