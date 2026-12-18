# Smart Home Energy Intelligence – Predicting Appliance Energy Consumption

## Project Overview

This project develops a machine learning system to forecast household appliance energy consumption using historical electricity measurements, environmental sensor readings and time-related features.

The system predicts appliance energy consumption for the next 10-minute interval and provides an interactive Streamlit application for generating forecasts.

## Project Objectives

- Analyse household energy consumption patterns.
- Identify important predictive features.
- Develop a Random Forest regression model.
- Compare model performance against a persistence baseline.
- Evaluate prediction performance on held-out data.
- Develop an interactive energy forecasting application.

## Dataset

The project uses the **UCI Appliances Energy Prediction Dataset**, collected from a residential building in Belgium.

- Total observations: 19,735
- Original features and columns: 29
- Recording interval: 10 minutes
- Target variable: Appliances energy consumption (Wh)
- Machine learning task: Regression

Dataset source: https://archive.ics.uci.edu/dataset/374/appliances-energy-prediction

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook
- Google Colab

## Project Structure

```
Smart-Home-Energy-Intelligence/
├── modals/
│   ├── energy_model.joblib
│   └── metadata.json
├── notebook/
│   └── Smart_Home_Energy_Forecasting.ipynb
├── reports/
│   └── Visualisation graphs
├── src/
│   └── app.py
├── README.md
└── requirements.txt
```

## Methodology

1. Dataset collection and quality assessment
2. Exploratory data analysis
3. Data preprocessing and feature engineering
4. Chronological data splitting
5. Persistence baseline development
6. Random Forest model training
7. Model evaluation and comparison
8. Feature importance analysis
9. Streamlit application development

## Model Evaluation

The models are evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

Chronological splitting is used to maintain the temporal order of the observations and reduce the risk of data leakage.

## Streamlit Application

The interactive application allows users to provide recent electricity consumption measurements, temperature, humidity and calendar information to estimate appliance energy consumption for the next 10 minutes.

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/BharatKumarUdayagiri/Smart-Home-Energy-Intelligence-Predicting-Appliance-Energy-Consumption.git
```

Navigate to the project folder and install the dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Run the Streamlit application:

```bash
python3 -m streamlit run src/app.py
```

Open the application at:

http://localhost:8501

## Business Applications

- Smart home energy management
- Short-term electricity consumption forecasting
- Identification of potential energy demand peaks
- Energy-efficient appliance scheduling
- Household energy consumption monitoring

## Limitations

The dataset represents measurements from a single residential building. Therefore, additional data and external validation are required before applying the model to different households and environmental conditions.

## Future Improvements

- Collect data from multiple households.
- Explore advanced time-series forecasting models.
- Integrate real-time smart meter data.
- Introduce energy-saving recommendations.
- Deploy the application on a cloud platform.

