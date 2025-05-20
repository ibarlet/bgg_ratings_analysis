# Pull the top 1000 games from the BoardGameGeek API to get the 
import pandas as pd
import requests
import io

# First read the base pages to get the item IDs for the top X games
# Start with the top 1000 (10 pages)
base_url = "https://boardgamegeek.com/browse/boardgame/page/"
ranked_games = pd.DataFrame()
for i in range(1, 11):
    url = base_url + str(i) + "?sort=rank&sortdir=asc"
    print(f"Checking {url}")
    page = requests.get(url)
    if page.status_code != 200:
        print(f"Error: {page.status_code} for page {i}")
        continue

    # Parse the HTML to get the game info
    # I get table failures here on page 11, which seems odd - not worth debugging right now as 1000 games is plenty
    df = pd.read_html(io.StringIO(page.text), extract_links="body")[0]
    # Pull the link in the thubnail colum to get the game id and drop the links elsewhere
    df.columns = df.columns.str.strip()
    df = df.drop(columns=["Shop"])
    for col in df.columns:
        if col == "Thumbnail image":
            df[col] = df[col].apply(lambda x: x[1] if isinstance(x, tuple) else x)
            df = df.dropna().reset_index(drop=True)
            df = df.rename(columns={"Thumbnail image": "Game ID"})
        else:
            df[col] = df[col].apply(lambda x: x[0] if isinstance(x, tuple) else x)
    
    df["Game ID"] = df["Game ID"].str.extract(r'(\d+)').astype(int)
    df["Title"] = df['Title'].str.split('(').str[0].str.strip()

    ranked_games = pd.concat([ranked_games, df], ignore_index=True)

ranked_games.to_csv("data/ranked_games.csv", index=False)