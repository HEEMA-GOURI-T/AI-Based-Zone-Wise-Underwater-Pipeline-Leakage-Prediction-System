# AI-Based Zone-Wise Underwater Pipeline Leakage Prediction (software)
Flow: simulator -> React/Nginx -> Spring Boot -> FastAPI model -> PostgreSQL -> dashboard

## Run
1. Install Docker and Python 3.
2. `docker compose up --build`
3. In another terminal: `python simulator.py`
4. Open http://localhost:3000 (password: admin123)

## Limits
- The model is trained on synthetic data, so its accuracy says nothing about real pipelines.
- It detects a likely current leak from one reading; forecasting future leaks needs time-series data.
- Demo passwords only. Change them and use HTTPS before any real deployment.
