
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Germany Automotive Analytics",
    page_icon="🚗",
    layout="wide"
)

# Dashboard title
st.title("🚗 Germany Automotive Market Analytics")
st.caption("Used Vehicle Market Analysis | Germany | 2011–2021")

# Connect to Snowflake
@st.cache_data(ttl=600)
def load_data():
    connection = st.connection("snowflake")
    session = connection.session()

    query = """
        SELECT
            MAKE,
            MODEL,
            FUEL,
            GEAR,
            OFFERTYPE,
            MILEAGE,
            PRICE,
            YEAR,
            HP
        FROM AUTOMOTIVE_DB.CAR_ANALYTICS.CLEANED_CARS
    """

    return session.sql(query).to_pandas()


try:
    df = load_data()

    # Convert numerical columns
    for col in ["PRICE", "MILEAGE", "YEAR", "HP"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    makes = ["All"] + sorted(df["MAKE"].dropna().unique().tolist())
    fuels = ["All"] + sorted(df["FUEL"].dropna().unique().tolist())
    gears = ["All"] + sorted(df["GEAR"].dropna().unique().tolist())

    selected_make = st.sidebar.selectbox("Manufacturer", makes)
    selected_fuel = st.sidebar.selectbox("Fuel Type", fuels)
    selected_gear = st.sidebar.selectbox("Transmission", gears)

    filtered = df.copy()

    if selected_make != "All":
        filtered = filtered[filtered["MAKE"] == selected_make]

    if selected_fuel != "All":
        filtered = filtered[filtered["FUEL"] == selected_fuel]

    if selected_gear != "All":
        filtered = filtered[filtered["GEAR"] == selected_gear]

    # KPI calculations
    total_cars = len(filtered)
    avg_price = filtered["PRICE"].mean()
    avg_mileage = filtered["MILEAGE"].mean()
    avg_hp = filtered["HP"].mean()

    st.divider()

    st.subheader("Market Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Vehicles", f"{total_cars:,}")
    c2.metric(
        "Average Price",
        f"€{avg_price:,.0f}" if pd.notna(avg_price) else "N/A"
    )
    c3.metric(
        "Average Mileage",
        f"{avg_mileage:,.0f} km" if pd.notna(avg_mileage) else "N/A"
    )
    c4.metric(
        "Average Horsepower",
        f"{avg_hp:,.0f} HP" if pd.notna(avg_hp) else "N/A"
    )

    st.divider()

    # Manufacturer analysis
    st.subheader("Manufacturer Analysis")

    make_analysis = (
        filtered.groupby("MAKE")
        .agg(
            TOTAL_CARS=("PRICE", "count"),
            AVERAGE_PRICE=("PRICE", "mean")
        )
        .reset_index()
        .sort_values("TOTAL_CARS", ascending=False)
        .head(10)
    )

    left, right = st.columns(2)

    with left:
        st.write("Top 10 Manufacturers by Listings")
        st.bar_chart(
            make_analysis.set_index("MAKE")["TOTAL_CARS"]
        )

    with right:
        st.write("Average Price by Manufacturer")
        st.bar_chart(
            make_analysis.set_index("MAKE")["AVERAGE_PRICE"]
        )

    st.divider()

    # Fuel analysis
    st.subheader("Fuel Type Analysis")

    fuel_analysis = (
        filtered.groupby("FUEL")
        .size()
        .sort_values(ascending=False)
    )

    left, right = st.columns(2)

    with left:
        st.write("Vehicle Distribution by Fuel")
        st.bar_chart(fuel_analysis)

    with right:
        st.write("Average Price by Fuel Type")
        fuel_prices = (
            filtered.groupby("FUEL")["PRICE"]
            .mean()
            .sort_values(ascending=False)
        )
        st.bar_chart(fuel_prices)

    st.divider()

    # Transmission analysis
    st.subheader("Transmission Analysis")

    gear_analysis = (
        filtered.groupby("GEAR")
        .agg(
            TOTAL_CARS=("PRICE", "count"),
            AVERAGE_PRICE=("PRICE", "mean")
        )
        .reset_index()
    )

    st.dataframe(gear_analysis, use_container_width=True)

    # Price distribution
    st.divider()
    st.subheader("Vehicle Price Distribution")

    price_data = filtered.dropna(subset=["PRICE"]).copy()

    price_data["PRICE_CATEGORY"] = pd.cut(
        price_data["PRICE"],
        bins=[0, 5000, 10000, 20000, 30000, 50000, float("inf")],
        labels=[
            "Below €5,000",
            "€5,000–€10,000",
            "€10,000–€20,000",
            "€20,000–€30,000",
            "€30,000–€50,000",
            "Above €50,000"
        ],
        right=False
    )

    price_distribution = (
        price_data.groupby("PRICE_CATEGORY", observed=False)
        .size()
    )

    st.bar_chart(price_distribution)

    # Raw data
    st.divider()
    st.subheader("Vehicle Data Explorer")

    st.dataframe(
    filtered.head(1000),
    width="stretch"
)

    st.caption(
        f"Showing up to 1,000 records out of {total_cars:,} filtered vehicles."
    )

except Exception as e:
    st.error("Unable to load the Snowflake data.")
    st.exception(e)
