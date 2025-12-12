# Development Environment Setup Guide

## Quick Start

### 1. Environment Variables
```bash
cp .env.example .env
# Edit .env and add your API keys
```

### 2. Python Environment (using uv)
```bash
# Create virtual environment
uv venv

# Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows

# Install dependencies
uv pip install -r requirements.txt
```

### 3. Docker Services
```bash
# Start all services
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### 4. Access Services
- **Airflow UI**: http://localhost:8080 (admin/admin)
- **Spark Master UI**: http://localhost:8081
- **ClickHouse HTTP**: http://localhost:8123

### 5. Initialize ClickHouse Schema
```bash
# Connect to ClickHouse
docker exec -it clickhouse clickhouse-client

# Or run init script
docker exec -it clickhouse clickhouse-client --queries-file /docker-entrypoint-initdb.d/init_schema.sql
```

## Project Structure
```
demo-trading/
├── src/                    # Source code
│   ├── collectors/         # Data collection
│   ├── storage/            # Bronze layer
│   ├── etl/                # ETL pipelines
│   ├── indicators/         # Technical indicators
│   ├── validation/         # Data quality
│   ├── strategies/         # Trading strategies
│   ├── backtesting/        # Backtest engine
│   └── monitoring/         # Metrics
├── dags/                   # Airflow DAGs
├── spark-jobs/             # Spark jobs
├── sql/                    # SQL scripts
├── tests/                  # Tests
├── data/                   # Data storage
│   ├── bronze/
│   ├── silver/
│   └── gold/
└── .venv/                  # Virtual environment
```

## Development Workflow

### Run Tests
```bash
source .venv/bin/activate
pytest tests/
pytest tests/ --cov=src --cov-report=html
```

### Code Quality
```bash
# Format code
black src/

# Lint
flake8 src/
pylint src/

# Type check
mypy src/
```

## Troubleshooting

### Docker Issues
```bash
# Reset Docker environment
docker-compose down -v
docker-compose up -d
```

### Python Environment
```bash
# Recreate virtual environment
rm -rf .venv
uv venv
uv pip install -r requirements.txt
```

### Port Conflicts
If ports are already in use, edit `docker-compose.yml`:
- Airflow: 8080 → 8090
- Spark: 8081 → 8091
- ClickHouse: 8123 → 8133

## Next Steps
1. Configure API keys in `.env`
2. Start Docker services
3. Begin Sprint 1: Story 1.1 (KRX API Integration)
