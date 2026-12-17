#######################################################################################
#Pie chart: What percentage of chart appearances belongs to the five most frequent artist credits compared with all others?
#######################################################################################
#import modules 
import pandas as pd
import plotly.express as px

#Open cleaned csv file
df = pd.read_csv("billboard_songs.csv")

# 1. Count appearances per artist
artist_counts = df["Artist(s)"].value_counts()

# 2. Top 5 most frequent appearing artists and how many times they appear
top5_artists = artist_counts.head(5)

# 3. Top 5 artists vs all other artists
# sum of all appearances of the top 5 artists
top_5_total = top5_artists.sum() 
# sum of all the appearences of the other artists
others_total = artist_counts.iloc[5:].sum()

# 4. Create pie chart
fig3 = px.pie(names = ["Top 5 artists", "Other artists"], values=[top_5_total, others_total],
              title = "Top 5 artists vs other artists chart appearances")

# 5. Store it in html
fig3.write_html("pie_chart.html")

# 6. Display the pie chart
fig3.show()

#######################################################################################
#Word Cloud: What are the most frequently used words in song titles?
#######################################################################################
#import modules 
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

#csv file is already opened: df = pd.read_csv("billboard_songs.csv")

text = " ".join(df["Song Title"].dropna().astype(str).str.lower())

#Create Word Cloud
#collocations = False because we don't want word combinations
#random_state = controls the randomness of the word cloud's layout
cloud = WordCloud(width=800, height = 400,
                  collocations = False, random_state = 42,
                  stopwords = STOPWORDS,
                  background_color ="pink").generate(text)

#Displays an image inside a Matplotlib figure
plt.imshow(cloud)

#No axis
plt.axis("off")

#Display the Word Cloud image on your screen
plt.show()

