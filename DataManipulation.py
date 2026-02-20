import pandas as pd
import numpy as np

# Reading datasets by using read_csv from pandas package
movie = pd.read_csv("/Users/gauravmadhav/Documents/GreatLearning/DataManipulation/movie.csv")
user = pd.read_csv("/Users/gauravmadhav/Documents/GreatLearning/DataManipulation/user.csv")
ratings = pd.read_csv("/Users/gauravmadhav/Documents/GreatLearning/DataManipulation/ratings.csv")

# Understanding datasets
print(user.head())
print(user.shape)
print(user.info())
print(user.describe())

print("*" * 50)
print(movie.head())
print(movie.shape)
print(movie.info())
print(movie.describe())

print("*" * 50)
print(ratings.head())
print(ratings.shape)
print(ratings.info())
print(ratings.describe())
print("*" * 50)

# How many movies belong to a particular genre?
print(movie.columns)
genres = ['Action', 'Adventure',
       'Animation', 'Childrens', 'Comedy', 'Crime', 'Documentary', 'Drama',
       'Fantasy', 'Film-Noir', 'Horror', 'Musical', 'Mystery', 'Romance',
       'Sci-Fi', 'Thriller', 'War', 'Western']

print('The number of genres present in the movie dataset are ', len(genres))
print(movie[genres].sum())
print(movie[genres].sum().sort_values(ascending=False))

# Can we find the movies that have more than one genre?
movie["Number of Genres"] = movie.loc[:, genres].sum(axis=1)
print(movie.head())
print(movie[movie['Number of Genres']>1])
movie[movie['Number of Genres']>1].shape

#Can we find the genres that are most liked by the users?
df_merge = movie.merge(ratings, on = 'movie id', how = 'inner')
df_merge.head()

for i in genres:
    print(i,':' , df_merge[df_merge[i]==1].rating.mean())

# Can we find which movies have been most preferred by the users?
avg_rating = df_merge.groupby(['movie title'])[['rating']].mean().reset_index()
avg_rating.rename(columns={'rating':'Avg_rating'},inplace=True)
print(avg_rating.sort_values(ascending=False, by= 'Avg_rating'))

# So can we find which movies are rated most of the times?
movie_count = df_merge.groupby(['movie title'])['rating'].count().reset_index()
movie_count.rename(columns={'rating':'Rating_counts'},inplace=True)
print(movie_count.sort_values(ascending=False, by= 'Rating_counts'))
# let's check movies which are rated more than 100 times
movie_100 = movie_count[movie_count['Rating_counts']>100]
print(movie_100)
df_top = avg_rating.merge(movie_100, on = 'movie title', how = 'inner')
print(df_top.sort_values(ascending=False, by='Avg_rating').head(25))
print(df_top.sort_values(ascending=False, by='Rating_counts').head(25))

# Can we extract some relationship between demographic details of the users and ratings for the movies?
df_merge_all = df_merge.merge(user, on = 'user id', how = 'inner')
print(user['gender'].value_counts(normalize=True))
print(df_merge_all.groupby('gender').rating.mean())
print(df_merge_all.groupby('occupation').rating.mean().sort_values(ascending= False))