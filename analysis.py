import pandas as pd
import matplotlib.pyplot as plt
import os

# create outputs folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# load data
df = pd.read_csv("data/books.csv")

# clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# basic dataset info
print("Columns:")
print(df.columns)

print("\nInfo:")
df.info()

print("\nNull values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

# summary statistics
print("\nAverage rating:")
print(df["user_rating"].mean())

print("\nAverage price:")
print(df["price"].mean())

print("\nGenre counts:")
print(df["genre"].value_counts())

print("\nTop 10 authors by number of bestselling books:")
print(df["author"].value_counts().head(10))

# top authors chart
top_authors = df["author"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_authors.plot(kind="bar")
plt.title("Top 10 Authors by Number of Bestselling Books")
plt.xlabel("Author")
plt.ylabel("Number of Books")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("outputs/top_authors.png")
plt.show()

# rating distribution chart
plt.figure(figsize=(8, 5))
plt.hist(df["user_rating"], bins=10)
plt.title("Distribution of User Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("outputs/rating_distribution.png")
plt.show()

# price vs rating scatter plot
plt.figure(figsize=(8, 5))
plt.scatter(df["price"], df["user_rating"])
plt.title("Price vs User Rating")
plt.xlabel("Price")
plt.ylabel("User Rating")
plt.tight_layout()
plt.savefig("outputs/price_vs_rating.png")
plt.show()

# most reviewed books
top_reviewed = df.sort_values(by="reviews", ascending=False).head(10)

print("\nTop 10 Most Reviewed Books:")
print(top_reviewed[["name", "author", "reviews"]])

# top rated books
top_rated = df.sort_values(by="user_rating", ascending=False).head(10)

print("\nTop Rated Books:")
print(top_rated[["name", "author", "user_rating"]])

# average rating by genre
genre_avg_rating = df.groupby("genre")["user_rating"].mean()

print("\nAverage Rating by Genre:")
print(genre_avg_rating)

plt.figure(figsize=(6, 4))
genre_avg_rating.plot(kind="bar")
plt.title("Average Rating by Genre")
plt.xlabel("Genre")
plt.ylabel("Average User Rating")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/genre_avg_rating.png")
plt.show()

# books per year
books_per_year = df["year"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
books_per_year.plot(kind="line", marker="o")
plt.title("Number of Bestselling Books by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("outputs/books_per_year.png")
plt.show()