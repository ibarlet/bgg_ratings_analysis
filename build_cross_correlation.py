# Build cross correlation between ratings and mechanics categories
import pandas as pd

# Set up the data folder
data_folder = "./data/"
game_rankings = pd.read_csv(f"{data_folder}ranked_games.csv")

all_correlations = pd.DataFrame(columns=["Game 1", "Game 2", "Correlation", "Shared Categories", "Shared Mechanics"])

num_rows = len(game_rankings)

for i in range(num_rows):
    game1_id = game_rankings.iloc[i]["Game ID"]
    game1_title = game_rankings.iloc[i]["Title"]
    print(f"Comparing {game1_title} to all other games")

    # Load the ratings for game 1
    ratings_1 = pd.read_pickle(f"{data_folder}ratings/{game1_id}_ratings.pkl")
    mech_cat_1 = pd.read_pickle(f"{data_folder}ratings/{game1_id}_mech_cat.pkl")

    # Iterate through all later games
    for j in range(i + 1, num_rows):
        game2_id = game_rankings.iloc[j]["Game ID"]
        game2_title = game_rankings.iloc[j]["Title"]

        # Load the ratings for game 2
        ratings_2 = pd.read_pickle(f"{data_folder}ratings/{game2_id}_ratings.pkl")
        mech_cat_2 = pd.read_pickle(f"{data_folder}ratings/{game2_id}_mech_cat.pkl")

        # Merge the ratings on the user and calculate the correlation
        merged_ratings = pd.merge(ratings_1[['User', 'Rating']], ratings_2[['User', 'Rating']], on="User", how="inner").set_index("User")
        if len(merged_ratings) < 3:
            continue
        correlation = merged_ratings.corr().iloc[0,1]

        # Find shared categories and mechanics
        shared_categories = set(mech_cat_1[mech_cat_1['Type'] == 'Category']['Value']).intersection(set(mech_cat_2[mech_cat_2['Type'] == 'Category']['Value']))
        shared_mechanics = set(mech_cat_1[mech_cat_1['Type'] == 'Mechanic']['Value']).intersection(set(mech_cat_2[mech_cat_2['Type'] == 'Mechanic']['Value']))

        single_correlation = pd.DataFrame({"Game 1": [game1_title], "Game 2": [game2_title], "Correlation": [correlation], "Mutual Reviewers": [len(merged_ratings)], "Shared Categories": [shared_categories], "Shared Mechanics": [shared_mechanics]})
        all_correlations = pd.concat([all_correlations, single_correlation], ignore_index=True)

all_correlations.to_pickle(f"{data_folder}all_correlations.pkl")
