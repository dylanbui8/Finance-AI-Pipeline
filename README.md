# AI-Powered Financial Market Pipeline

An automated daily pipeline that collects S&P 500 stock prices and news headlines,
cleans them with dbt, runs machine learning and local AI models, and shows the
results in an interactive dashboard. Everything runs free on a MacBook.

## Status

- [x] Step 1: Mac setup and repo
- [x] Step 2: Download price data
- [x] Step 3: Load and clean with DuckDB and dbt
- [ ] Step 4: First dashboard
- [ ] Step 5: Automate with Dagster
- [ ] Step 6: Anomaly detection model
- [ ] Step 7: News and fine-tuned sentiment model
- [ ] Step 8: Local AI features with Ollama
- [ ] Step 9: Volatility forecasting
- [ ] Step 10: Full dashboard and model monitoring
- [ ] Step 11: Airflow version, case study and cloud diagram

## Architecture

### dbt lineage
Raw price files flow through staging, intermediate and mart models:

![dbt lineage graph](docs/images/dbt_lineage.png)

## Tech Stack

| Area | Tools |
| --- | --- |
| Language | Python 3.11 |
| Database | DuckDB |
| Data cleaning | dbt |
| Scheduling | Dagster, Airflow (Docker) |
| Machine learning | scikit-learn, LightGBM, Hugging Face Transformers |
| Local AI | Ollama |
| Dashboard | Streamlit, Plotly |
| Version control | Git, GitHub |

## How to Run

1. Clone the repo
2. Create the virtual environment:
   `python3.11 -m venv .venv && source .venv/bin/activate`
3. Install the libraries:
   `python -m pip install -r requirements.txt`
4. Download prices:
   `python -m src.ingest.prices`
5. Build and test the clean tables:
   `cd dbt && dbt build`

## Progress Log

**Step 1:** Set up the development environment, project folder structure,
virtual environment and Git workflow.

**Step 2:** Built an incremental download script for 10 years of daily S&P 500
prices (about 1.5 million rows from 503 companies), saved as Parquet files
partitioned by year and month. Reruns only fetch new days. Added a pytest check
for the ticker list.

**Step 3:** Built a dbt project on DuckDB with staging, intermediate and mart
models. Added moving averages, volatility and volume z-scores, plus data tests
for unique keys, missing values and impossible prices. All tests pass.