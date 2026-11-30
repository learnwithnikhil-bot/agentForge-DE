# ⚡ AgentForge DE

An open-source Agentic AI platform for Data Engineering
operations, skill development, evaluation and benchmarking.

## Project Vision

AgentForge DE aims to combine traditional Data Engineering
with Agentic AI to investigate pipeline failures, validate
data quality and evaluate AI agent reliability.

Inspired by Uber Engineering's approach to reusable
agent skills and continuous evaluation.

## Current Release

Version: v0.0.1
Status: Active Development

## Implemented Features

- Streamlit application shell
- Dashboard navigation
- Platform overview
- Dynamic system environment information

## Planned Features

- Synthetic data generation
- ETL and ELT pipelines
- Data quality monitoring
- Pipeline failure simulation
- AI-powered root cause analysis
- Reusable agent skill registry
- Agent evaluation and benchmarking
- Execution observability

## Current Technology Stack

- Python 3.13
- Streamlit
- Git
- GitHub

## Getting Started

### Clone the repository

    git clone https://github.com/learnwithnikhil-bot/agentForge-DE.git
    cd agentForge-DE

### Create a virtual environment

    python3.13 -m venv .venv
    source .venv/bin/activate

### Install dependencies

    python -m pip install -r requirements.txt

### Launch the application

    python -m streamlit run app.py

## Development Milestones

| Day | Milestone | Status |
|-----|-----------|--------|
| 1 | Application Foundation | Implemented |
| 2 | Synthetic Data Generation | Planned |
| 3 | Data Ingestion | Planned |
| 4 | ETL Pipeline | Planned |
| 5 | Data Quality Monitoring | Planned |

## License

Apache License 2.0

## Visual Development Journey

### Day 1 — Application Foundation

![Day 1 Dashboard](docs/milestones/day-01/dashboard.png)

## Day 2 — Synthetic Data Generation Studio

### Implemented Features

- Configurable synthetic e-commerce data generation
- Customer, product, and order datasets
- Primary and foreign key relationships
- Automated data quality validation
- Raw CSV data persistence
- Interactive dataset explorer
- Business analytics dashboard
- CSV dataset downloads
- Automated positive and negative testing
- Maximum-volume testing

### Performance Benchmark

| Metric | Result |
|---|---:|
| Maximum customers | 10,000 |
| Maximum products | 2,000 |
| Maximum orders | 100,000 |
| Total records | 112,000 |
| Automated tests | 13 |
| Test pass rate | 100% |
| Maximum-volume test | 1.06 seconds |
| Total test execution | 1.78 seconds |

Benchmarks recorded locally on a MacBook Air using Python 3.13.17.

### Visual Milestones

#### Data Generation Studio
![Data Generation](docs/milestones/day-02/01-data-generation.png)

#### Data Quality Validation
![Data Quality](docs/milestones/day-02/02-data-quality.png)

#### Business Analytics
![Business Analytics](docs/milestones/day-02/03-business-analytics.png)

#### Automated Testing
![Automated Tests](docs/milestones/day-02/04-automated-tests.png)

### Run Automated Tests

```bash
python -m pytest tests/ -v
```

### Known Limitations

- Synthetic data generation is not yet reproducible using a fixed seed.
- CSV storage overwrites previously generated datasets.
- Maximum-volume benchmarking covers backend processing only.
- CSV persistence tests do not directly exercise save_datasets().

## Day 3 — Data Ingestion Engine (v0.0.3)

### Implemented Features

- Automated CSV dataset discovery
- Schema registry and schema validation
- Configurable batch processing
- Record-level validation
- Partial acceptance and data quarantine
- Unique execution identifiers
- Execution timing and throughput monitoring
- Persistent SQLite execution history
- Interactive Streamlit ingestion dashboard

### Verified Results

- 11,500 records successfully processed
- 100% acceptance rate for clean datasets
- Invalid records successfully quarantined
- 19 automated tests passed

### Milestone Screenshots

![Ingestion Dashboard](docs/milestones/day-03/01-ingestion-dashboard.png)

![Execution Analytics](docs/milestones/day-03/02-execution-analytics.png)

![Execution History](docs/milestones/day-03/03-execution-history.png)

![Automated Tests](docs/milestones/day-03/04-automated-tests.png)