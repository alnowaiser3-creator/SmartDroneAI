# SmartDroneAI - Model Compatibility Check

import joblib

MODEL_PATH = "models/drone_model.pkl"

model = joblib.load(MODEL_PATH)

print("\n" + "=" * 45)
print("SMARTDRONEAI - MODEL INSPECTION")
print("=" * 45)

print("\nModel type:")
print(type(model).__name__)

print("\nNumber of training features:")
print(model.n_features_in_)

print("\nTraining feature names:")

if hasattr(model, "feature_names_in_"):

    for feature in model.feature_names_in_:
        print("-", feature)

else:
    print("Feature names are not stored in the model.")

print("\nModel inspection completed!")
print("=" * 45)