# import the ML model
import pickle
import pandas as pd

# import the model from the pickle file
with open("model/patient_model.pkl", "rb") as f:
    model = pickle.load(f)

# MLFlow
MODEL_VERSION = "1.0.0"

# Get class labels from the model (important for mapping predictions to class names)
class_labels = model.classes_.tolist() # high, mediun, low

def predict_output(user_input: dict):
    df = pd.DataFrame([user_input])

    # Predict the class
    predicted_class = model.predict(df)[0]

    # Get probabilities for each class
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    # Create mapping: {class_name: probability}
    class_prob = dict(zip(class_labels, map(lambda p: round(p, 4), probabilities)))

    return {
        "predicted_category": predicted_class,
        "confidence": round(confidence, 4),
        "class_probabilities": class_prob
    }
