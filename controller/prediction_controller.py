
from fastapi.responses import JSONResponse
from model.predict import predict_output, model, MODEL_VERSION
from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse

def home():
    return {"Message": "Insurance Premium Prediction API"}

def health_check():
    return {
        "status": "OK",
        "version": MODEL_VERSION,
        "model_loaded": model is not None,
        "message": "The API is healthy and ready to accept requests."
    }

def predict_premium(data: UserInput, response_model=PredictionResponse):
    user_input = {
        'bmi': data.bmi,
        'lifestyle_risk': data.lifestyle_risk,
        'age_group': data.age_group,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation,
    }

    try:
        # Perform prediction using the loaded ML model
        prediction = predict_output(user_input)
        return JSONResponse(status_code=200, content={"response": prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))