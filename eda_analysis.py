import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("books_dataset.csv")

print("=== Dataset Shape ===")
print(df.shape)

print("\n=== First 5 Rows ===")
print(df.head())

print("\n=== Missing Values ===")
print(df.isnull().sum())

df["Price"] = df["Price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

print("\n=== Basic Statistics ===")
print(df.describe())

print("\n=== Average Price ===")
print(f"£{df['Price'].mean():.2f}")

print("\n=== Books per Rating ===")
print(df["Rating"].value_counts().sort_index())

plt.figure(figsize=(8,5))
sns.countplot(x="Rating", data=df, palette="Blues")
plt.title("Number of Books by Rating")
plt.xlabel("Rating (1-5)")
plt.ylabel("Number of Books")
plt.savefig("rating_distribution.png")
plt.show()

plt.figure(figsize=(8,5))
sns.histplot(df["Price"], bins=20, color="coral")
plt.title("Price Distribution of Books")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.savefig("price_distribution.png")
plt.show()

plt.figure(figsize=(8,5))
avg_price = df.groupby("Rating")["Price"].mean()
avg_price.plot(kind="bar", color="teal")
plt.title("Average Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")
plt.savefig("avg_price_by_rating.png")
plt.show()

print("\nEDA Complete! 3 charts saved!")