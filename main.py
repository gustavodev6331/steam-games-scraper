import csv

from scraper import get_game_data

games = []


app_ids = [1091500, 730, 570]

for app_id in app_ids:
    game_info = get_game_data(app_id)
    games.append(game_info)

if not games:
    print("This app doesn't have any games")


else:
    with open('data/steam_games.csv', 'w', newline='', encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=games[0].keys())
        writer.writeheader()
        writer.writerows(games)