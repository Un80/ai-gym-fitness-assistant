from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pose_trainer import start_workout
from diet_chatbot import diet_advice
from habit_tracker import workout_prediction

app = FastAPI()

# Allow React to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Gym Backend Running"}

@app.get("/start-workout")
def workout():
    start_workout()
    return {"status": "Workout Started"}

@app.get("/diet")
def diet(weight: int, goal: str):
    return diet_advice(weight, goal)

@app.get("/habit")
def habit(days: int):
    return {"prediction": workout_prediction(days)}