from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from backend.game import FermiPicoBagel

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store current game instance
current_game = None

@app.post("/start")
def start_game():
    global current_game
    current_game = FermiPicoBagel()
    return {"message": "Game started", "length": current_game.length}

@app.post("/guess")
async def make_guess(request: Request):
    global current_game
    if not current_game:
        return {"result": "No game running. Start a new game first."}
    data = await request.json()
    guess = data.get("guess", "")
    
    # Validate guess
    if len(guess) != current_game.length or not guess.isdigit():
        return {"result": "Invalid guess. Please enter a valid number."}
    
    result = current_game.check_guess(guess)
    return {"result": result}

@app.get("/history")
def get_history():
    global current_game
    if not current_game:
        return {"history": []}
    return {"history": current_game.get_history()}  # ✅ returns list of (guess, result)
