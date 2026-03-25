import requests
import pandas as pd

BASE_URL = "https://fantasy.premierleague.com/api/"

def get_data():
    bootstrap = requests.get(BASE_URL + "bootstrap-static/").json()
    elements = pd.DataFrame(bootstrap["elements"])
    teams = pd.DataFrame(bootstrap["teams"])

    return elements, teams

def last_5_gw_top_players():
    return [
        {
            "team": "Arsenal",
            "players": [
                {"name": "Saka", "form": 8.5},
                {"name": "Odegaard", "form": 7.9},
                {"name": "Martinelli", "form": 7.5},
                {"name": "Rice", "form": 7.2},
                {"name": "Saliba", "form": 6.8},
            ],
        },
        {
            "team": "Liverpool",
            "players": [
                {"name": "Salah", "form": 9.2},
                {"name": "Nunez", "form": 7.8},
                {"name": "Diaz", "form": 7.4},
                {"name": "Szoboszlai", "form": 7.0},
                {"name": "Van Dijk", "form": 6.9},
            ],
        },
    ]