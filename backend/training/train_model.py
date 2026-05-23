import os
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

current_dir = os.path.dirname(os.path.abspath(__file__))

# Load dataset
data = pd.read_csv("dataset.csv")

# Features
X = data[[
    "filler_words",
    "avg_sentence_length",
    "vocab_richness"
]]

# Target
y = data["score"]

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Save model
model_path = os.path.join(current_dir, "../ml_models/speech_score_model.pkl")
joblib.dump(model, model_path)

print("Model trained and saved successfully!")