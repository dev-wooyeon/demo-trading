# Stock Data Automation + Backtesting System

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

주식 시장 데이터를 자동으로 수집, 저장, 가공하여 반복 가능한 백테스트 환경을 제공하는 데이터 엔지니어링 플랫폼입니다.

## 🎯 프로젝트 개요

이 프로젝트는 프로덕션급 데이터 파이프라인 구축을 통해 데이터 엔지니어링 역량을 습득하는 것을 목표로 합니다.

### 주요 특징

- **Bronze-Silver-Gold 레이어 아키텍처**: 현대적인 데이터 레이크 패턴 적용
- **스타 스키마 모델링**: ClickHouse 기반 분석 최적화 데이터 마트
- **Strategy Pattern 백테스트**: 플러그인 방식의 확장 가능한 전략 프레임워크
- **프로덕션급 스택**: Airflow, Spark, ClickHouse, Great Expectations

## 🏗️ 시스템 아키텍처

```
Airflow Orchestration
        ↓
Data Collection (KRX API, yfinance)
        ↓
Bronze Layer (Raw Parquet)
        ↓
Silver Layer (Cleaned Parquet) + Data Quality Validation
        ↓
Gold Layer (ClickHouse Star Schema)
        ↓
Backtesting Engine
```

## 🛠️ 기술 스택

- **Orchestration**: Apache Airflow 2.7+
- **Data Processing**: Apache Spark 3.5+
- **OLAP Database**: ClickHouse 23.8+
- **Data Quality**: Great Expectations 0.18+
- **Language**: Python 3.11+
- **Storage**: Parquet (Bronze/Silver), ClickHouse (Gold)

## 📁 프로젝트 구조

```
demo-trading/
├── src/                    # 소스 코드
│   ├── collectors/         # 데이터 수집 (KRX, yfinance)
│   ├── storage/            # Bronze Layer 저장
│   ├── etl/                # Bronze→Silver→Gold 변환
│   ├── indicators/         # 기술 지표 계산
│   ├── validation/         # 데이터 품질 검증
│   ├── strategies/         # 백테스트 전략
│   ├── backtesting/        # 백테스트 엔진
│   ├── monitoring/         # 모니터링 및 메트릭
│   └── utils/              # 유틸리티
├── dags/                   # Airflow DAG 정의
├── spark-jobs/             # Spark 작업
├── sql/                    # ClickHouse 스키마
├── tests/                  # 테스트 코드
├── data/                   # 데이터 저장소
│   ├── bronze/             # 원시 데이터
│   ├── silver/             # 정제 데이터
│   └── gold/               # 분석 데이터
├── docs/                   # 문서
├── config/                 # 설정 파일
├── docker-compose.yml      # Docker 환경
└── requirements.txt        # Python 의존성
```

## 🚀 시작하기

### 사전 요구사항

- Python 3.11+
- Docker & Docker Compose
- Git

### 설치 및 실행

1. **저장소 클론**
```bash
git clone <repository-url>
cd demo-trading
```

2. **환경 변수 설정**
```bash
cp .env.example .env
# .env 파일을 편집하여 API 키 등을 설정
```

3. **Python 가상환경 생성**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

4. **Docker 서비스 실행**
```bash
docker-compose up -d
```

5. **서비스 접속**
- Airflow UI: http://localhost:8080 (admin/admin)
- Spark UI: http://localhost:8081
- ClickHouse: http://localhost:8123

## 📊 데이터 파이프라인

### 데이터 수집
- **국내 주식**: KRX 공공데이터 API (10개 종목)
- **해외 주식**: yfinance (10개 종목)
- **데이터 범위**: 최근 1년 일봉 데이터

### 데이터 처리
1. **Bronze Layer**: 원시 데이터 Parquet 저장
2. **Silver Layer**: 중복 제거, 정제, 품질 검증
3. **Gold Layer**: 스타 스키마 변환, ClickHouse 로드

### 백테스트
- Strategy Pattern 기반 전략 정의
- 성과 지표: CAGR, MDD, Sharpe Ratio
- 결과 시각화

## 🧪 테스트

```bash
# 전체 테스트 실행
pytest tests/

# 커버리지 포함
pytest tests/ --cov=src --cov-report=html
```

## 📝 환경 변수

주요 환경 변수는 `.env.example`을 참고하세요:

- `KRX_API_KEY`: KRX 공공데이터 API 키
- `CLICKHOUSE_PASSWORD`: ClickHouse 비밀번호
- `AIRFLOW__CORE__FERNET_KEY`: Airflow 암호화 키

## 🤝 기여 가이드

1. Feature 브랜치 생성 (`git checkout -b feature/amazing-feature`)
2. 변경사항 커밋 (`git commit -m 'Add amazing feature'`)
3. 브랜치 푸시 (`git push origin feature/amazing-feature`)
4. Pull Request 생성

## 📄 라이선스

MIT License

## 👤 작성자

**Noah**

## 🙏 감사의 말

이 프로젝트는 데이터 엔지니어링 학습을 위해 제작되었습니다.

---

**Status**: 🚧 In Development (MVP Phase)
