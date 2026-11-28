# Steam Games Scraper

A Python project that collects video game information from the Steam Store API and exports the results to a CSV file.

## Features

- Retrieves game information using the Steam Store API.
- Extracts game name, App ID, price, release date, developer, and genre.
- Handles free games that do not have a price overview.
- Exports collected data to a CSV file.
- Supports multiple Steam App IDs.

## Technologies

- Python
- Requests
- CSV
- Steam Store API

## Project Structure

```text
steam-games-scraper/
│
├── data/
│   └── steam_games.csv
│
├── main.py
├── scraper.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/gustavodev6331/steam-games-scraper.git
```

2. Navigate to the project directory:

```bash
cd steam-games-scraper
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script:

```bash
python main.py
```

The script retrieves information for the configured Steam App IDs and exports the results to:

```text
data/steam_games.csv
```

## Example Output

| Name | App ID | Price | Developer |
|---|---:|---:|---|
| Cyberpunk 2077 | 1091500 | $59.99 | CD PROJEKT RED |
| Counter-Strike 2 | 730 | Free | Valve |
| Dota 2 | 570 | Free | Valve |

*Prices and game information may change over time.*

## Data Source

Data is retrieved from the [Steam Store API](https://store.steampowered.com/api/).
