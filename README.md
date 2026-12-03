# Insurance Premium Predictor

A machine learning project that predicts an individual's **insurance
premium category** --- `Low`, `Medium`, or `High` --- using personal,
lifestyle, income, occupation, and location-related information.

The application uses **FastAPI** for the prediction API and
**Streamlit** for the user interface. A trained machine learning model
is loaded from `model/patient_model.pkl` and used to generate a category
prediction, confidence score, and class-wise probabilities.

> **Note:** This project predicts a premium category, not an exact
> insurance premium amount.

## Features

-   Interactive Streamlit interface for entering user details.
-   FastAPI REST API for prediction requests.
-   Pydantic validation for incoming user data.
-   Automatic feature engineering:
    -   Body Mass Index (BMI), calculated from weight and height.
    -   Lifestyle risk, derived from smoking status and BMI.
    -   Age group, derived from age.
    -   City tier, derived from the configured city lists.
-   Model output includes:
    -   Predicted category (`Low`, `Medium`, or `High`).
    -   Prediction confidence.
    -   Probability for each class.
-   Dockerfiles and Docker Compose configuration for containerized
    deployment.

## Project Demo Video
Watch the complete project demonstration here:
https://www.loom.com/share/a97e919139ec44e78b07c1935848c85d

## Tech Stack

-   Python
-   Scikit-learn
-   Pandas
-   FastAPI
-   Pydantic
-   Streamlit
-   Requests
-   Docker and Docker Compose

## Project Structure

``` text
Insurance Predictor/
├── app.py
├── requirements.txt
├── Dockerfile.backend
├── Dockerfile.frontend
├── docker-compose.yml
├── config/
│   └── city_tier.py
├── controller/
│   └── prediction_controller.py
├── frontend/
│   └── predition_FE.py
├── model/
│   ├── patient_model.pkl
│   └── predict.py
├── router/
│   └── prediction.py
└── schema/
    ├── user_input.py
    └── prediction_response.py
```

## Input Features

The Streamlit form collects the following information:

  Input           Description
  --------------- ----------------------------
  Age             User's age
  Weight          Weight in kilograms
  Height          Height in metres
  Annual Income   Annual income in LPA
  Smoker          Whether the user smokes
  City            User's city of residence
  Occupation      User's occupation category

The backend derives additional model features from these inputs:

  Derived feature   How it is derived
  ----------------- --------------------------------------------------
  BMI               Weight / (Height × Height)
  Lifestyle risk    Based on smoking status and BMI
  Age group         Based on the user's age
  City tier         Based on the city lists in `config/city_tier.py`

## Run Locally

### 1. Clone the repository

``` bash
git clone https://github.com/PriyankaChauhan06/insurance-predictor.git
cd insurance-predictor
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

**macOS / Linux:**

``` bash
python3 -m venv myenv
source myenv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Start the FastAPI backend

From the project root, run:

``` bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

API root: <http://localhost:8000/> || <http://13.203.228.251:8501/>

Interactive API documentation: <http://localhost:8000/docs> || <http://13.203.228.251:8000/>

Health check: <http://localhost:8000/health> || <http://13.203.228.251:8000/health>

### 5. Start the Streamlit frontend

Open a second terminal, activate the same virtual environment, and run:

``` bash
streamlit run frontend/predition_FE.py
```

Open the local Streamlit URL shown in the terminal (normally
<http://localhost:8501> || <http://13.203.228.251:8501/>).

For local use with separate processes, configure the frontend API URL
as:

``` python
API_URL = "http://127.0.0.1:8000/predict"
```

When running with Docker Compose, the frontend should use the backend
service hostname:

``` python
API_URL = "http://backend:8000/predict"
```

For a separately hosted frontend and backend, configure the frontend to
use the deployed backend's public `/predict` URL.

## API Usage

### Endpoint

``` http
POST /predict
```

### Example request

``` json
{
  "age": 30,
  "weight": 65,
  "height": 1.7,
  "income_lpa": 10,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

Valid occupation values:

-   `retired`
-   `freelancer`
-   `student`
-   `government_job`
-   `business_owner`
-   `unemployed`
-   `private_job`

### Example response

``` json
{
  "response": {
    "predicted_category": "Medium",
    "confidence": 0.84,
    "class_probabilities": {
      "High": 0.10,
      "Low": 0.06,
      "Medium": 0.84
    }
  }
}
```

The values above are illustrative; actual results depend on the input
and trained model.

## Run with Docker

The repository contains separate Dockerfiles for the backend and
frontend.

Build the images from the project root:

``` bash
docker build -f Dockerfile.backend -t insurance-predictor-backend .
docker build -f Dockerfile.frontend -t insurance-predictor-frontend .
```

The provided `docker-compose.yml` currently references the published
Docker Hub images. To run those images:

``` bash
docker compose pull
docker compose up -d
```

Then open:

-   Streamlit frontend: <http://localhost:8501> || <http://13.203.228.251:8501>
-   FastAPI API docs: <http://localhost:8000/docs> || <http://13.203.228.251:8000/docs>

Make sure the frontend API URL points to `http://backend:8000/predict`
when the two services run together in Docker Compose.

## Deployment Notes

-   The FastAPI backend can be deployed as a web service on a platform
    such as Render.
-   The Streamlit frontend can be deployed on Streamlit Community Cloud.
-   When the frontend and backend are deployed separately, the frontend
    must call the backend's public URL rather than `localhost` or the
    Docker Compose service name `backend`.
-   Keep API URLs configurable through environment variables or the
    hosting platform's secrets/settings rather than hard-coding
    deployment-specific URLs.
-   The model file `model/patient_model.pkl` and the city configuration
    file must be included in the backend deployment.

## Limitations

-   The application predicts a premium **category**, not a currency
    amount.
-   Prediction results depend on the model and the data used to train
    it.
-   City tier classification is based on the manually maintained city
    lists in `config/city_tier.py`.
-   The output is an ML estimate for learning/demo purposes and should
    not be treated as an official insurance quote or financial/insurance
    advice.

## Author

**Priyanka Chauhan**

## License

No license has been specified for this repository yet.
