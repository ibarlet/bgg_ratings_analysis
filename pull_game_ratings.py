# Note that this code uses the older version of the BGG API and will no longer run
# Check the data pulls we want to use
import pandas as pd
import requests
import os
import xml.etree.ElementTree as ET
import time
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

OVERWITE = False

def get_with_rate_limit(url, base_wait_time = 1.5, base_wait_time_429=60):
    success = False
    wait_time = base_wait_time
    while not success:
        page = requests.get(url)
        if page.status_code == 200:
            success = True
        elif page.status_code == 429:
            wait_time = base_wait_time_429
            logger.info(f"Rate limit hit, sleeping for {wait_time} seconds")       
            if wait_time > 3600:
                raise Exception("Rate limit exceeded for too long")
            time.sleep(wait_time)
            wait_time *= 2
        else:
            logger.error(f"Error: {page.status_code} for URL {url}")
            return None
    
    time.sleep(base_wait_time)
    return page

data_folder = "./data/"
ranked_games = pd.read_csv(f"{data_folder}ranked_games.csv")
os.makedirs(f"{data_folder}ratings/", exist_ok=True)

for game in ranked_games.iterrows():
    game_id = game[1]["Game ID"]
    title = game[1]["Title"]

    if os.path.exists(f"{data_folder}ratings/{game_id}_ratings.pkl") and (not OVERWITE):
        logger.info(f"Game {game_id} already exists, skipping")
        continue

    # First pull the stats page
    url = f"https://boardgamegeek.com/xmlapi2/thing?id={game_id}&stats=1"
    page = get_with_rate_limit(url)
    if page is None:
        logger.warning(f"Non Handled Error for game {game_id}, skipping")
        continue

    # Parse the XML to get the game info
    tree = ET.ElementTree(ET.fromstring(page.content))
    root = tree.getroot()
    # Extract the metadata that will be on all pages
    mechanics = []
    categories = []
    users_rated = 0


    for elem in root.iter():
        if elem.tag == "link":
            if elem.attrib.get("type") == "boardgamemechanic":
                mechanics.append(elem.attrib.get("value"))
            elif elem.attrib.get("type") == "boardgamecategory":
                categories.append(elem.attrib.get("value"))
        elif elem.tag == "usersrated":
            users_rated = int(elem.attrib.get("value"))
            total_pages = users_rated // 100 + 1

    mechanics_df = pd.DataFrame(mechanics, columns=["Value"])
    mechanics_df["Type"] = "Mechanic"
    categories_df = pd.DataFrame(categories, columns=["Value"])
    categories_df["Type"] = "Category"
    
    mech_cat = pd.concat([mechanics_df, categories_df], ignore_index=True)
    mech_cat["Game ID"] = game_id


    users = []
    ratings = []
    for i in range(1, total_pages + 1):
        if i%20 == 1:
            logger.info(f"Checking page {i} of {total_pages} for game {game_id}")
        url = f"https://boardgamegeek.com/xmlapi2/thing?id={game_id}&ratingcomments=1&pagesize=100&page={i}"
        page = get_with_rate_limit(url)
        if page is None:
            logger.warning(f"Non Handled Error for game {game_id}, page {page}, skipping")
            continue

        # Parse the XML to get the game info
        tree = ET.ElementTree(ET.fromstring(page.content))
        root = tree.getroot()

        # Extract the ratings and comments
        for elem in root.iter("comment"):
            if elem.attrib.get("username") is not None:
                users.append(elem.attrib.get("username"))
                ratings.append(elem.attrib.get("rating"))

    # Create a DataFrame from the ratings and comments
    user_rating_df = pd.DataFrame({"User": users, "Rating": ratings})
    user_rating_df['Rating'] = user_rating_df['Rating'].astype(float)
    user_rating_df['Game ID'] = game_id

    # Save the DataFrame to a CSV file
    user_rating_df.to_pickle(f"{data_folder}ratings/{game_id}_ratings.pkl")
    mech_cat[['Game ID', 'Type', 'Value']].to_pickle(f"{data_folder}ratings/{game_id}_mech_cat.pkl")
