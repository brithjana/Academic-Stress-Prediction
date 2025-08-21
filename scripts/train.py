
import os
import pickle
import joblib
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, mean_squared_error

BASE = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(BASE, "dataset", "academicStress.csv")
MODEL_OUT = os.path.join(BASE, "models", "model.pkl")
SCALER_OUT = os.path.join(BASE, "models", "scaler.pkl")

if not os.path.exists(DATA):
    raise FileNotFoundError("Dataset not found at: " + DATA)

df = pd.read_csv(DATA)
print("Loaded dataset shape:", df.shape)
print(df.head())

# Basic column normalization
df.columns = [c.strip().replace("\n"," ").replace("  "," ") for c in df.columns]

expected = {"Academic_Stage","Peer_Pressure","Academic_Pressure_Home","Study_Environment","Coping_Strategy","Bad_Habits","Academic_Competition","Stress_Index"}
if not expected.issubset(set(df.columns)):
    raise ValueError(f"Dataset missing required columns. Found: {df.columns.tolist()}")

# Ensure numeric types
df["Peer_Pressure"] = pd.to_numeric(df["Peer_Pressure"], errors="coerce")
df["Academic_Pressure_Home"] = pd.to_numeric(df["Academic_Pressure_Home"], errors="coerce")
df["Academic_Competition"] = pd.to_numeric(df["Academic_Competition"], errors="coerce")
df["Stress_Index"] = pd.to_numeric(df["Stress_Index"], errors="coerce")

# Drop rows with missing target
df = df.dropna(subset=["Stress_Index"])
if df.empty:
    raise ValueError("No rows with valid Stress_Index found after cleaning.")

X = df.drop(columns=["Stress_Index"])
y = df["Stress_Index"].astype(int)

numeric_features = ["Peer_Pressure","Academic_Pressure_Home","Academic_Competition"]
categorical_features = ["Academic_Stage","Study_Environment","Coping_Strategy","Bad_Habits"]

numeric_transformer = Pipeline([("imputer", SimpleImputer(strategy="median")),("scaler", StandardScaler())])
categorical_transformer = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),("ohe", OneHotEncoder(handle_unknown="ignore"))])

preprocessor = ColumnTransformer([("num", numeric_transformer, numeric_features),("cat", categorical_transformer, categorical_features)])

# Train both classifier and regressor and pick best
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y if len(y.unique())>1 else None)

clf_pipe = Pipeline([("preproc", preprocessor), ("model", RandomForestClassifier(n_estimators=200, random_state=42))])
reg_pipe = Pipeline([("preproc", preprocessor), ("model", RandomForestRegressor(n_estimators=300, random_state=42))])

clf_pipe.fit(X_train, y_train)
reg_pipe.fit(X_train, y_train)

y_pred_clf = clf_pipe.predict(X_test)
acc = accuracy_score(y_test, y_pred_clf)
f1 = f1_score(y_test, y_pred_clf, average="macro") if len(y.unique())>1 else 0

y_pred_reg = reg_pipe.predict(X_test)
rmse = mean_squared_error(y_test, y_pred_reg, squared=False)
y_pred_reg_round = np.clip(np.rint(y_pred_reg), y.min(), y.max()).astype(int)
f1_reg = f1_score(y_test, y_pred_reg_round, average="macro") if len(y.unique())>1 else 0

print("Classifier acc:", acc, "f1:", f1)
print("Regressor rmse:", rmse, "f1(rounded):", f1_reg)

# choose by macro-f1 (regressor rounded vs classifier)
best = clf_pipe if f1 >= f1_reg else reg_pipe
print("Selected best model:", type(best.named_steps['model']).__name__)

# Save pipeline and scaler (scaler inside transformer)
os.makedirs(os.path.join(BASE,"models"), exist_ok=True)
joblib.dump(best, MODEL_OUT)

# Extract numeric scaler to save separately
fitted_preproc = best.named_steps["preproc"]
num_pipe = fitted_preproc.named_transformers_["num"]
scaler = num_pipe.named_steps["scaler"]
with open(SCALER_OUT,"wb") as f:
    pickle.dump(scaler, f)

print("Saved model to:", MODEL_OUT)
print("Saved scaler to:", SCALER_OUT)
