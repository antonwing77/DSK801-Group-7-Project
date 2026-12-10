import pandas as pd

# Read the data collected from Billboard csv file.
df = pd.read_csv("billboard_songs_raw.csv")

# Keep the columns used in the project.
columns = ["Year", "Rank", "Song Title", "Artist(s)"]
df = df[columns].copy()

# Fix the numbers and remove extra spaces from the text.
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Rank"] = pd.to_numeric(df["Rank"], errors="coerce")

for col in ["Song Title", "Artist(s)"]:
    df[col] = df[col].astype("string").str.strip()

# Remove quotation marks around titles, if they are present.
df["Song Title"] = df["Song Title"].str.strip('"')

# Remove rows with missing information or invalid chart positions.
df = df.dropna(subset=columns)
df = df[df["Year"].between(1980, 2025) & df["Rank"].between(1, 100)]

# Use whole numbers for the year and rank.
df["Year"] = df["Year"].astype(int)
df["Rank"] = df["Rank"].astype(int)

# Remove repeated rows and put the charts in order.
df = df.drop_duplicates()
df = df.sort_values(["Year", "Rank"]).reset_index(drop=True)

# Save the cleaned data for the analysis and dashboard.
df.to_csv("billboard_songs.csv", index=False)

print("Cleaning complete.")
print(f"Number of songs: {len(df)}")
print("Saved as billboard_songs.csv")
