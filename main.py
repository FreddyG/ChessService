from fastapi import FastAPI
import chess.pgn
import io
app = FastAPI()

"""
Usefull references:
http://127.0.0.1:8000/docs
https://www.w3schools.com/tags/ref_httpmethods.asp
https://fastapi.tiangolo.com/features/#automatic-docs
"""
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/analyses")
async def parse_analyses(my_pgn : str):
    first_game = chess.pgn.read_game(io.StringIO(my_pgn))
    return {"message": "Game well received"}
