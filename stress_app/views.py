import os
import pickle
import numpy as np
from django.shortcuts import render

# Load the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "model.pkl")
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# Mappings for categorical features
academic_stage_map = {
    "Undergraduate": 0,
    "Postgraduate": 1,
    "PhD": 2
}

study_env_map = {
    "peaceful": 0,
    "distracting": 1,
    "stressful": 2
}

coping_strategy_map = {
    "analyzing the problem with intellect": 0,
    "ignoring the problem": 1,
    "seeking social support": 2
}

bad_habits_map = {
    "none": 0,
    "smoking": 1,
    "alcohol": 2,
    "drugs": 3
}

def index(request):
    prediction = None
    error_message = None

    if request.method == "POST":
        try:
            academic_stage = academic_stage_map.get(request.POST["academic_stage"], -1)
            peer_pressure = int(request.POST["peer_pressure"])
            academic_pressure_home = int(request.POST["academic_pressure_home"])
            study_environment = study_env_map.get(request.POST["study_environment"], -1)
            coping_strategy = coping_strategy_map.get(request.POST["coping_strategy"], -1)
            bad_habits = bad_habits_map.get(request.POST["bad_habits"], -1)
            academic_competition = int(request.POST["academic_competition"])

            features = np.array([
                academic_stage,
                peer_pressure,
                academic_pressure_home,
                study_environment,
                coping_strategy,
                bad_habits,
                academic_competition
            ]).reshape(1, -1)

            prediction = model.predict(features)[0]

        except Exception as e:
            error_message = str(e)

    return render(request, "stress_app/index.html", {
        "prediction": prediction,
        "error": error_message
    })
