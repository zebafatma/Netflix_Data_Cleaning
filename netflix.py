import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load dataset
data = pd.read_csv("netflix1.csv")

# Preview
print(data.head())
print(data.info())
print("Shape of dataset:", data.shape)

# 1. Missing Values Check
print("\nMissing Values:\n", data.isnull().sum())

plt.figure(figsize=(10, 6))
sns.heatmap(data.isnull(), cbar=False, cmap="coolwarm")
plt.title("Missing Values Heatmap")
plt.show()

# 2. Content Type Distribution
plt.figure(figsize=(6, 6))
sns.countplot(x='type', data=data, hue='type', palette="Set2", legend=False)
plt.title("Movies vs TV Shows on Netflix")
plt.show()

plt.figure(figsize=(6, 6))
data['type'].value_counts().plot.pie(autopct='%1.1f%%', colors=['#ff9999','#66b3ff'])
plt.title("Netflix Content Share")
plt.ylabel("")
plt.show()

# 3. Ratings Distribution
ratings = data['rating'].value_counts().reset_index()
ratings.columns = ['rating', 'count']

plt.figure(figsize=(10, 6))
sns.barplot(x='rating', y='count', data=ratings, palette="coolwarm", hue='rating', legend=False)
plt.title("Distribution of Ratings on Netflix")
plt.xticks(rotation=45)
plt.show()

# 4. Top Countries
top_ten_countries = data['country'].value_counts().head(10).reset_index()
top_ten_countries.columns = ['country', 'count']

plt.figure(figsize=(10, 6))
sns.barplot(x='country', y='count', data=top_ten_countries, palette="viridis", hue='country', legend=False)
plt.title("Top 10 Countries with Netflix Content")
plt.xticks(rotation=45)
plt.show()

# 5. Content Added Over Time
data['date_added'] = pd.to_datetime(data['date_added'])
data['year_added'] = data['date_added'].dt.year

plt.figure(figsize=(12, 6))
sns.countplot(x='year_added', data=data, palette="cubehelix", hue='year_added', legend=False)
plt.title("Content Added to Netflix Over Years")
plt.xticks(rotation=45)
plt.show()

# 6. Monthly Trend
data['month_added'] = data['date_added'].dt.month
monthly = data['month_added'].value_counts().sort_index()

plt.figure(figsize=(12, 6))
plt.plot(monthly.index, monthly.values, marker="o", color="orange")
plt.title("Monthly Content Addition Trend")
plt.xticks(range(1, 13), ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
plt.ylabel("Content Count")
plt.grid(True)
plt.show()

# 7. Popular Genres
genres = data['listed_in'].str.split(', ', expand=True).stack().value_counts().head(15).reset_index()
genres.columns = ['Genre', 'Count']

plt.figure(figsize=(12, 6))
sns.barplot(x='Genre', y='Count', data=genres, palette="mako", hue='Genre', legend=False)
plt.title("Top 15 Genres on Netflix")
plt.xticks(rotation=90)
plt.show()

# 8. Word Cloud of Genres
text = " ".join(data['listed_in'].dropna())
wordcloud = WordCloud(width=1000, height=500, background_color='black', colormap="plasma").generate(text)

plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Netflix Genres WordCloud")
plt.show()

# 9. Duration Analysis
# 9. Duration Analysis
movies = data[data['type'] == 'Movie'].copy()
tvshows = data[data['type'] == 'TV Show'].copy()

movies['duration_int'] = movies['duration'].str.extract(r'(\d+)').astype(float)
tvshows['seasons_int'] = tvshows['duration'].str.extract(r'(\d+)').astype(float)

plt.figure(figsize=(12, 6))
sns.histplot(movies['duration_int'], kde=True, color="red", bins=30)
plt.title("Distribution of Movie Durations (in minutes)")
plt.xlabel("Minutes")
plt.show()

plt.figure(figsize=(12, 6))
sns.countplot(x='seasons_int', data=tvshows, palette="Set1", hue='seasons_int', legend=False)
plt.title("Distribution of TV Show Seasons")
plt.xlabel("Number of Seasons")
plt.show()

# 10. Top Directors
directors = data['director'].value_counts().dropna().head(10).reset_index()
directors.columns = ['director', 'count']

plt.figure(figsize=(10, 6))
sns.barplot(x='director', y='count', data=directors, palette="cubehelix", hue='director', legend=False)
plt.title("Top 10 Directors on Netflix")
plt.xticks(rotation=45)
plt.show()

print("Netflix Data Analysis Completed Successfully!")

# Key Insights Summary

print("\nKey Insights from Netflix Dataset Analysis:\n")

# 1. Content Type Distribution
movies_count = data[data['type'] == 'Movie'].shape[0]
tv_count = data[data['type'] == 'TV Show'].shape[0]
print(f"1.Netflix has {movies_count} Movies and {tv_count} TV Shows. "
      f"Movies make up {movies_count/(movies_count+tv_count)*100:.2f}% of total content.")

# 2. Ratings Distribution
most_common_rating = data['rating'].mode()[0]
print(f"2.The most common rating is '{most_common_rating}', "
      "showing Netflix content is largely aimed at general audiences.")

# 3. Country with Most Content
top_country = data['country'].value_counts().idxmax()
print(f"3.The country with the highest content on Netflix is {top_country}.")

# 4. Growth Trend
year_most_content = data['year_added'].value_counts().idxmax()
print(f"4.The year {year_most_content} had the maximum number of content additions.")

# 5. Popular Genres
top_genre = data['listed_in'].str.split(', ', expand=True).stack().value_counts().idxmax()
print(f"5.The most popular genre on Netflix is '{top_genre}'.")

# 6. Duration Insights
avg_movie_duration = movies['duration_int'].mean()
avg_tv_seasons = tvshows['seasons_int'].mean()
print(f"6.On average, Movies run for about {avg_movie_duration:.0f} minutes, "
      f"and TV Shows last about {avg_tv_seasons:.0f} seasons.")

# 7. Top Director
top_director = data['director'].value_counts().dropna().idxmax()
print(f"7.The most featured director is {top_director}.")
