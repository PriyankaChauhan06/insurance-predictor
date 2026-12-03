import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL","http://127.0.0.1:8000/predict")

st.set_page_config(
    page_title="Test Insurance Premium Predictor",
    page_icon="🛡️",
    layout="centered"
)

st.title("Insurance Premium Predictor")
st.markdown("Enter your details below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox("Are you a smoker?", options=[True, False])
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox(
    "Occupation",
    ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
)

if st.button("Predict Premium Category"):
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(API_URL, json=input_data, timeout=30)
        if response.status_code == 200:
            result = response.json()

            st.success(
                f"Predicted Category: **{result['response']['predicted_category']}**  \n\n"
                f"Confidence: **{result['response']['confidence']:.2f}**  \n\n"
                f"**Class Probabilities:**  \n"
                f"High: **{result['response']['class_probabilities']['High']:.2f}**  \n"
                f"Low: **{result['response']['class_probabilities']['Low']:.2f}**  \n"
                f"Medium: **{result['response']['class_probabilities']['Medium']:.2f}**"
            )

            # response = result["response"]
            # st.html(f"""
            #     <div style="background-color: #0e3b2e; padding: 20px; border-radius: 10px; color: #4ade80">
            #         <h4>Predicted Category: {response['predicted_category']}</h4>
            #         <p>Confidence: {response['confidence']:.2f}</p>
            #         <h4>Class Probabilities:</h4>
            #         <p>High: {response['class_probabilities']['High']:.2f}</p>
            #         <p>Low: {response['class_probabilities']['Low']:.2f}</p>
            #         <p>Medium: {response['class_probabilities']['Medium']:.2f}</p>
            #     </div>
            # """)
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
    except requests.exceptions.RequestException as e:
        st.error(f"Could not connect to FastAPI: {e}")