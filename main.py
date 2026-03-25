from fastapi import FastAPI
from data_script import last_5_gw_top_players
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/top-players")
def get_top_players():
    return last_5_gw_top_players()