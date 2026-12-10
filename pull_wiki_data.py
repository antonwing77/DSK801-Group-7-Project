import time
from io import StringIO

import pandas as pd
import requests

# needed so wikipedia doesn't block it
headers = {"User-Agent": "BillboardScraper/0.1 (university project)"}
# each years table goes in here
all_years = []

for year in range(1980, 2026):
    url = f"https://en.wikipedia.org/wiki/Billboard_Year-End_Hot_100_singles_of_{year}"
    try:
        # grabs the page with the requests first
        html = requests.get(url, headers=headers).text
        # only keep tables that have "Title" in it
        table = pd.read_html(StringIO(html), match="Title")[0]

        # find the columns by name since the numb column is weird sometimes
        rank_col = [c for c in table.columns if "No" in c or "№" in c][0]
        '''
        Here is another way of writing it (expanded form) ^^^
        matches = []
        for c in table.columns:
            if "No" in c or "№" in c:
                matches.append(c)
        rank_col = matches[0]
        '''
        title_col = [c for c in table.columns if "Title" in c][0]
        artist_col = [c for c in table.columns if "Artist" in c][0]
        # keep the 3 cols and use the same names every year
        df = table[[rank_col, title_col, artist_col]]
        df.columns = ["Rank", "Song Title", "Artist(s)"]
        df = df.dropna(how="all")  # drops empty rows
        # makes the year the first column
        df.insert(0, "Year", year)
        all_years.append(df)
    except Exception as e:
        # if a year breaks just say so and keep going instead of crashing
        print(year, "failed:", e)
    # wait to prevent rate limiting from wiki
    time.sleep(1)
# stack all the years into one big table
songs = pd.concat(all_years, ignore_index=True)
songs["Rank"] = songs["Rank"].astype(int)
songs.to_csv("billboard_songs_raw.csv", index=False)
print(f"saved {len(songs)} rows to csv")