import time
from io import StringIO

import pandas as pd
import requests

headers = {"User-Agent": "BillboardScraper/0.1 (university project)"}

all_years = []

for year in range(1980, 2026):
    url = f"https://en.wikipedia.org/wiki/Billboard_Year-End_Hot_100_singles_of_{year}"
    try:
        html = requests.get(url, headers=headers).text
        table = pd.read_html(StringIO(html), match="Title")[0]

        # find the columns by name since the numb column is weird sometimes
        rank_col = [c for c in table.columns if "No" in c or "№" in c][0]
        title_col = [c for c in table.columns if "Title" in c][0]
        artist_col = [c for c in table.columns if "Artist" in c][0]

        df = table[[rank_col, title_col, artist_col]]
        df.columns = ["Rank", "Song Title", "Artist(s)"]
        df = df.dropna(how="all")  # drops empty rows
        df.insert(0, "Year", year)
        all_years.append(df)
    except Exception as e:
        print(year, "failed:", e)

    time.sleep(1)

songs = pd.concat(all_years, ignore_index=True)
songs["Rank"] = songs["Rank"].astype(int)
songs.to_csv("billboard_songs_raw.csv", index=False)
print(f"saved {len(songs)} rows to csv")