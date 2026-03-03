# Calculate some individual game stats for each game
import pandas as pd

# Set up the data folder
data_folder = "./data/"
game_rankings = pd.read_csv(f"{data_folder}ranked_games.csv")

all_stats = pd.DataFrame()

num_rows = len(game_rankings)

for i in range(num_rows):
    game_id = game_rankings.iloc[i]["Game ID"]
    game_title = game_rankings.iloc[i]["Title"]

    # Load the ratings and mechanics for the game
    ratings = pd.read_pickle(f"{data_folder}ratings/{game_id}_ratings.pkl")
    mech_cat = pd.read_pickle(f"{data_folder}ratings/{game_id}_mech_cat.pkl")

    # Calculate some basic stats
    avg_rating = ratings["Rating"].mean()
    num_ratings = ratings["Rating"].count()
    std_rating = ratings["Rating"].std()

    # Append the stats to the DataFrame
    all_stats = pd.concat([all_stats, pd.DataFrame({"Game": game_title,
                                                    "Average Rating": avg_rating, "Number of Ratings": num_ratings,
                                                    "Rating Std Dev": std_rating}, index=[0])], ignore_index=True)
    
all_stats.to_pickle(f"{data_folder}all_stats.pkl")
