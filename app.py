import streamlit as st
import pandas as pd

st.set_page_config(page_title="Amazon Bestselling Books Dashboard", layout="wide")

st.title("📊 Amazon Bestselling Books Dashboard")
st.markdown("""
Explore trends in Amazon’s bestselling books.
Use filters to analyze genres, ratings, pricing, and author popularity.
""")

# load data
df = pd.read_csv("data/books.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# sidebar filters
st.sidebar.header("Filters")

selected_genre = st.sidebar.selectbox(
    "Select Genre",
    options=["All"] + list(df["genre"].unique())
)

selected_year = st.sidebar.selectbox(
    "Select Year",
    options=["All"] + sorted(df["year"].unique())
)

search = st.sidebar.text_input("🔍 Search Book")

st.sidebar.subheader("Sort By")

sort_option = st.sidebar.selectbox(
    "Choose sorting",
    ["Default", "Highest Rating", "Most Reviewed", "Cheapest"]
)

# apply filters
filtered_df = df.copy()

if selected_genre != "All":
    filtered_df = filtered_df[filtered_df["genre"] == selected_genre]

if selected_year != "All":
    filtered_df = filtered_df[filtered_df["year"] == selected_year]

if search:
    filtered_df = filtered_df[
        filtered_df["name"].str.contains(search, case=False, na=False)
    ]

# apply sorting
if sort_option == "Highest Rating":
    filtered_df = filtered_df.sort_values(by="user_rating", ascending=False)

elif sort_option == "Most Reviewed":
    filtered_df = filtered_df.sort_values(by="reviews", ascending=False)

elif sort_option == "Cheapest":
    filtered_df = filtered_df.sort_values(by="price", ascending=True)

# key metrics
st.markdown("## 📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Books", len(filtered_df))

avg_rating = round(filtered_df["user_rating"].mean(), 2) if not filtered_df.empty else 0
avg_price = round(filtered_df["price"].mean(), 2) if not filtered_df.empty else 0

col2.metric("Avg Rating", avg_rating)
col3.metric("Avg Price", avg_price)

# download button
st.download_button(
    "⬇️ Download Filtered Data",
    filtered_df.to_csv(index=False),
    "filtered_books.csv",
    "text/csv"
)

if sort_option != "Default":
    st.write(f"Sorted by: {sort_option}")

# charts
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown("## 📚 Genre Distribution")
    st.bar_chart(filtered_df["genre"].value_counts(), height=350)

with chart_col2:
    st.markdown("## 👤 Top Authors")
    st.bar_chart(filtered_df["author"].value_counts().head(10), height=350)

st.markdown("## ⭐ Rating Distribution")
rating_counts = filtered_df["user_rating"].value_counts().sort_index()
st.bar_chart(rating_counts, height=400)

# most reviewed books
st.markdown("## 🔥 Most Reviewed Books")
top_reviewed = filtered_df.sort_values(by="reviews", ascending=False).head(5)
st.write(top_reviewed[["name", "author", "reviews"]])

# dataset preview
st.markdown("## 📄 Filtered Dataset")
st.write(filtered_df.head())

# insights
st.markdown("## 🧠 Key Insights")
st.write("""
- Most bestselling books have high ratings (above 4.5)
- Non-fiction books dominate the dataset
- Certain authors appear repeatedly in bestseller lists
- Price does not strongly affect ratings
""")

# footer
st.markdown("---")
st.markdown("Built with ❤️ using Python, Pandas & Streamlit")
