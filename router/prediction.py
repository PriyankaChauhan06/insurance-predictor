from fastapi import APIRouter
from schema.user_input import UserInput
from controller.prediction_controller import (home, health_check, predict_premium)

router = APIRouter()

router.get("/")(home)

router.get("/health")(health_check)

router.post("/predict")(predict_premium)