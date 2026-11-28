import csv
from scraper import get_game_data

games = []


app_ids = [1091500, 730, 570]

for app_id in app_ids:
    game_info = get_game_data(app_id)
    games.append(game_info)



with open ('data/steam_games.csv', 'w', newline='' , encoding="utf-8") as file:
    if games:
        writer = csv.DictWriter(file, fieldnames=games[0].keys())
        writer.writeheader()
        writer.writerows(games)

    else:
        "This app doesn't have any games"