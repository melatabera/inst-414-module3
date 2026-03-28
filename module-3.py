import pandas as pd
import matplotlib as plt

df = pd.read_csv("CLEANED_featured_Spotify_artist_info.csv")
artists = df[['names', 'monthly_listeners', 'popularity', 'genres']]
artists = artists.loc[artists.groupby('names')['monthly_listeners'].idxmax()]
artists = artists.reset_index(drop=True)

# Artist 1 - Taylor Swift
artist_1 = artists.loc[artists['names'] == 'taylor swift']
print(artist_1)

chosen_artists = ['sabrina carpenter', 'olivia rodrigo', 'gracie abrams', 
                                  'ariana grande', 'harry styles']

similar_artists = artists[artists['names'].isin(chosen_artists)]
print(similar_artists)

# Jaccquard similarity 
