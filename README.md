# Stock Price Prediction

This project builds an end-to-end stock price forecasting application using historical market data, feature engineering, multiple machine learning models, an API, and a Streamlit dashboard.

## Step 1: Dependency setup

The project uses a modern Python stack for data science, model training, API serving, visualization, and deployment.

### Package overview
- pandas: Tabular data loading and transformation.
- numpy: Numerical computation and array operations.
- matplotlib: Static plotting for EDA and diagnostics.
- plotly: Interactive plots for dashboards and analysis.
- scikit-learn: Regression models, preprocessing, metrics, and evaluation.
- xgboost: Gradient boosting model for structured data.
- lightgbm: Fast gradient boosting for tabular data.
- tensorflow: Deep learning support for LSTM models.
- yfinance: Download historical market data directly from Yahoo Finance.
- ta: Technical indicators such as RSI, MACD, and ATR.
- fastapi: High-performance REST API backend.
- uvicorn: ASGI server for FastAPI.
- streamlit: Interactive web dashboard.
- mlflow: Experiment tracking and model lifecycle management.
- optuna: Automated hyperparameter tuning.
- joblib: Saving and loading trained models.
- python-dotenv: Loading environment variables.
- sqlalchemy: SQLite integration and database support.
- requests: HTTP client for API interactions.
- pytest: Unit, integration, and API testing.

## Project structure

- data/raw: Raw CSV files downloaded from Yahoo Finance.
- data/processed: Cleaned and engineered datasets.
- notebooks: Jupyter notebooks for analysis and prototyping.
- src: Core training, preprocessing, evaluation, and prediction logic.
- api: FastAPI backend.
- streamlit_app: Streamlit frontend.
- tests: Automated tests.
- config: Configuration constants and environment helpers.

## Next step

The next step will initialize Git, create a virtual environment, and install the dependencies from this file.
