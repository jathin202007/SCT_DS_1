import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("imdb.csv.csv")

df["score"] = pd.to_numeric(df["score"], errors="coerce")
df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")

plt.figure(figsize=(8,5))
plt.hist(df["score"].dropna(), bins=10, edgecolor="black")
plt.title("Distribution of Movie Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["revenue"].dropna(), bins=20, edgecolor="black")
plt.title("Distribution of Movie Revenue")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

country_count = df["country"].value_counts().head(10)

plt.figure(figsize=(10,6))
country_count.plot(kind="bar", color="skyblue")
plt.title("Top 10 Countries by Number of Movies")
plt.xlabel("Country")
plt.ylabel("Number of Movies")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

genre_count = df["genre"].value_counts().head(10)

plt.figure(figsize=(12,6))
genre_count.plot(kind="bar", color="lightgreen")
plt.title("Top 10 Movie Genres")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()