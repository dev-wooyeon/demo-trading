---
inputDocuments:
  - /Users/noah/workspace/personal/demo-trading/docs/prd.md
  - /Users/noah/workspace/personal/demo-trading/docs/architecture.md
workflowType: 'epics-stories'
project_name: 'demo-trading'
user_name: 'Noah'
date: '2025-12-11'
---

# Epics and User Stories - Stock Data Automation + Backtesting System

**Author:** Noah  
**Date:** 2025-12-11  
**Version:** 1.0

## Overview

본 문서는 Stock Data Automation + Backtesting System의 구현을 위한 Epics와 User Stories를 정의합니다. PRD와 Architecture 문서를 기반으로 작성되었으며, MVP 범위에 집중합니다.

**MVP 목표:**
- 국내/해외 각 10개 종목, 1년치 일봉 데이터
- Bronze-Silver-Gold 레이어 파이프라인
- 기본 백테스트 엔진 (SMA Crossover 전략)
- Airflow 오케스트레이션
- 데이터 품질 검증

---

## Epic 1: Data Collection Infrastructure

**Epic Goal:** API를 통해 국내/해외 주식 데이터를 자동으로 수집하고 Bronze Layer에 저장하는 인프라를 구축한다.

**Business Value:** 신뢰할 수 있는 원시 데이터 확보는 전체 파이프라인의 기반이 됩니다.

**Priority:** P0 (Critical)

### User Stories

#### Story 1.1: KRX 공공데이터 API 연동

**As a** 데이터 엔지니어  
**I want to** KRX 공공데이터 API를 통해 국내 주식 데이터를 수집할 수 있다  
**So that** 한국 주식 시장 데이터를 자동으로 가져올 수 있다

**Acceptance Criteria:**
- [ ] KRX 공공데이터 API 키 발급 및 환경 변수 설정
- [ ] `KRStockCollector` 클래스 구현
  - `collect_daily_data(ticker, start_date, end_date)` 메서드
  - API Rate Limit 준수 (10,000 requests/day)
- [ ] 10개 종목 리스트 정의 (삼성전자, SK하이닉스, NAVER 등)
- [ ] 수집 성공 시 DataFrame 반환
- [ ] 수집 실패 시 에러 로깅 및 재시도 (최대 3회)
- [ ] 단위 테스트 작성 (Mock API 사용)

**Technical Notes:**
- `collectors/kr_stock_collector.py`
- 환경 변수: `KRX_API_KEY`
- 의존성: `requests`, `pandas`

---

#### Story 1.2: yfinance API 연동

**As a** 데이터 엔지니어  
**I want to** yfinance를 통해 미국 주식 데이터를 수집할 수 있다  
**So that** 미국 주식 시장 데이터를 자동으로 가져올 수 있다

**Acceptance Criteria:**
- [ ] `USStockCollector` 클래스 구현
  - `collect_daily_data(ticker, start_date, end_date)` 메서드
  - Rate Limiting: 요청 간 500ms 딜레이
- [ ] 10개 종목 리스트 정의 (AAPL, MSFT, GOOGL 등)
- [ ] 수집 성공 시 DataFrame 반환
- [ ] 수집 실패 시 에러 로깅 및 재시도 (최대 3회)
- [ ] 단위 테스트 작성

**Technical Notes:**
- `collectors/us_stock_collector.py`
- 의존성: `yfinance`, `pandas`
- Rate Limiter: Token Bucket 알고리즘

---

#### Story 1.3: Bronze Layer 저장소 구축

**As a** 데이터 엔지니어  
**I want to** 수집한 데이터를 Parquet 형식으로 Bronze Layer에 저장할 수 있다  
**So that** 원시 데이터를 영구 보존하고 재처리 가능성을 보장한다

**Acceptance Criteria:**
- [ ] Bronze Layer 디렉토리 구조 생성
  - `bronze/kr_stocks/date=YYYY-MM-DD/ticker=XXX/data.parquet`
  - `bronze/us_stocks/date=YYYY-MM-DD/ticker=XXX/data.parquet`
- [ ] Parquet 스키마 정의 (ticker, date, OHLCV, source, collected_at, collection_id)
- [ ] `BronzeLayerWriter` 클래스 구현
  - DataFrame을 Parquet로 저장
  - 파티셔닝 전략 적용 (date, ticker)
  - 메타데이터 추가 (수집 시간, 소스)
- [ ] 중복 저장 방지 로직 (같은 날짜/종목 재수집 시 덮어쓰기)
- [ ] 단위 테스트 작성

**Technical Notes:**
- `storage/bronze_layer.py`
- 저장소: 로컬 파일시스템 (MVP), MinIO (확장)
- 의존성: `pyarrow`, `pandas`

---

## Epic 2: Data Processing Pipeline (Bronze-Silver-Gold)

**Epic Goal:** Bronze-Silver-Gold 레이어 기반 데이터 파이프라인을 구축하여 원시 데이터를 분석 가능한 형태로 변환한다.

**Business Value:** 데이터 품질을 보장하고 백테스트에 최적화된 데이터 마트를 제공합니다.

**Priority:** P0 (Critical)

### User Stories

#### Story 2.1: Bronze → Silver 변환 (Spark ETL)

**As a** 데이터 엔지니어  
**I want to** Spark를 사용하여 Bronze Layer 데이터를 정제하고 Silver Layer에 저장할 수 있다  
**So that** 중복 제거, null 처리, 이상치 탐지가 완료된 깨끗한 데이터를 확보한다

**Acceptance Criteria:**
- [ ] `BronzeToSilverTransformer` Spark Job 구현
  - Bronze Layer Parquet 읽기
  - 중복 제거 (ticker, date 기준)
  - Null 값 필터링 (close, volume 필수)
  - 이상치 탐지 로직
    - 가격 음수 체크
    - 전일 대비 ±30% 초과 급등락 플래그
    - 거래량 0 체크
- [ ] 스키마 정규화 (컬럼명 통일, 데이터 타입 표준화)
- [ ] Silver Layer 저장 (Parquet, 파티셔닝: date)
- [ ] 처리 메타데이터 추가 (cleaned_at, validation_status)
- [ ] Spark UI에서 작업 모니터링 가능
- [ ] 단위 테스트 (PySpark 테스트)

**Technical Notes:**
- `etl/bronze_to_silver.py`
- Spark 설정: executor.memory=2g, parallelism=10
- 의존성: `pyspark`

---

#### Story 2.2: 데이터 품질 검증 (Great Expectations)

**As a** 데이터 엔지니어  
**I want to** Great Expectations를 사용하여 Silver Layer 데이터 품질을 검증할 수 있다  
**So that** 데이터 무결성을 보장하고 문제를 조기에 발견한다

**Acceptance Criteria:**
- [ ] Great Expectations 초기화 및 설정
- [ ] Expectation Suite 정의
  - `expect_column_values_to_not_be_null`: ticker, date, close
  - `expect_column_values_to_be_between`: close (0 이상), volume (0 이상)
  - `expect_column_values_to_match_regex`: ticker 형식 검증
  - `expect_column_values_to_be_unique`: (ticker, date) 조합
- [ ] Validation 실행 및 결과 저장
- [ ] 검증 실패 시 알림 (로그 출력)
- [ ] 검증 리포트 HTML 생성
- [ ] 단위 테스트 작성

**Technical Notes:**
- `validation/silver_expectations.py`
- 의존성: `great-expectations`
- 리포트 저장 경로: `validation_reports/`

---

#### Story 2.3: 기술 지표 생성 (SMA, EMA, RSI)

**As a** 데이터 엔지니어  
**I want to** Silver Layer 데이터에서 기술 지표를 계산할 수 있다  
**So that** 백테스트 전략에서 사용할 지표를 미리 준비한다

**Acceptance Criteria:**
- [ ] `TechnicalIndicatorCalculator` 클래스 구현
  - SMA (Simple Moving Average): 5일, 20일
  - EMA (Exponential Moving Average): 12일, 26일
  - RSI (Relative Strength Index): 14일
- [ ] Spark DataFrame에 지표 컬럼 추가
- [ ] 지표 계산 로직 검증 (알려진 값과 비교)
- [ ] 단위 테스트 작성 (샘플 데이터로 검증)

**Technical Notes:**
- `indicators/technical_indicators.py`
- 의존성: `pyspark`, `pandas`
- 참고: TA-Lib 알고리즘

---

#### Story 2.4: Silver → Gold 변환 (스타 스키마)

**As a** 데이터 엔지니어  
**I want to** Silver Layer 데이터를 스타 스키마로 변환하여 Gold Layer에 저장할 수 있다  
**So that** 백테스트 쿼리에 최적화된 데이터 마트를 제공한다

**Acceptance Criteria:**
- [ ] `SilverToGoldTransformer` Spark Job 구현
  - Fact Table 생성 (stock_price_fact)
    - date_key, stock_key, OHLCV, 기술 지표
  - Dimension Tables 생성
    - dim_stock: ticker, name, market, sector, country
    - dim_date: date, year, quarter, month, day, is_trading_day
    - dim_market: market_name, country, timezone
- [ ] Surrogate Key 생성 (stock_key, date_key)
- [ ] Fact/Dimension 조인 검증
- [ ] 단위 테스트 작성

**Technical Notes:**
- `etl/silver_to_gold.py`
- 의존성: `pyspark`

---

#### Story 2.5: ClickHouse 스키마 생성 및 데이터 로드

**As a** 데이터 엔지니어  
**I want to** ClickHouse에 스타 스키마 테이블을 생성하고 데이터를 로드할 수 있다  
**So that** 빠른 분석 쿼리를 실행할 수 있다

**Acceptance Criteria:**
- [ ] ClickHouse 테이블 DDL 작성
  - `stock_price_fact` (MergeTree, 월별 파티셔닝)
  - `dim_stock`, `dim_date`, `dim_market`
- [ ] `ClickHouseLoader` 클래스 구현
  - Spark DataFrame → ClickHouse 로드
  - Bulk Insert 최적화
- [ ] 인덱스 설정 (ORDER BY stock_key, date_key)
- [ ] 로드 성공 검증 (row count 확인)
- [ ] 쿼리 성능 테스트 (1년치 데이터 100ms 이내)
- [ ] 단위 테스트 작성

**Technical Notes:**
- `storage/clickhouse_loader.py`
- DDL: `sql/clickhouse_schema.sql`
- 의존성: `clickhouse-driver`

---

## Epic 3: Backtesting Framework

**Epic Goal:** Strategy Pattern 기반 백테스트 프레임워크를 구축하여 다양한 전략을 테스트할 수 있다.

**Business Value:** 재사용 가능한 프레임워크로 전략 검증 시간을 단축하고 일관된 성과 분석을 제공합니다.

**Priority:** P0 (Critical)

### User Stories

#### Story 3.1: Strategy Interface 정의

**As a** 백테스트 개발자  
**I want to** 전략을 정의하는 표준 인터페이스를 만들 수 있다  
**So that** 다양한 전략을 플러그인 방식으로 추가할 수 있다

**Acceptance Criteria:**
- [ ] `BaseStrategy` 추상 클래스 정의
  - `generate_signals(data: pd.DataFrame) -> pd.Series` (매수/매도 신호)
  - `get_name() -> str` (전략 이름)
- [ ] 샘플 전략 구현: `SMACrossoverStrategy`
  - 5일/20일 이동평균 크로스오버
  - 골든크로스 시 매수 신호 (1)
  - 데드크로스 시 매도 신호 (-1)
- [ ] 단위 테스트 작성 (샘플 데이터로 신호 검증)

**Technical Notes:**
- `strategies/base_strategy.py`
- `strategies/sma_crossover.py`
- 의존성: `pandas`, `abc`

---

#### Story 3.2: Backtest Engine 구현

**As a** 백테스트 개발자  
**I want to** 전략을 실행하고 성과를 계산하는 엔진을 만들 수 있다  
**So that** 전략의 수익률과 리스크를 평가할 수 있다

**Acceptance Criteria:**
- [ ] `BacktestEngine` 클래스 구현
  - ClickHouse에서 데이터 조회
  - 전략 신호 생성
  - 포지션 계산 (신호 기반 매수/매도)
  - 수익률 계산 (일별 수익률, 누적 수익률)
- [ ] 성과 지표 계산
  - CAGR (연평균 성장률)
  - MDD (Maximum Drawdown)
  - Sharpe Ratio
  - Win Rate
- [ ] `BacktestResult` 클래스 정의 (전략명, 지표, 수익률 시계열)
- [ ] 단위 테스트 작성

**Technical Notes:**
- `backtesting/engine.py`
- `backtesting/result.py`
- 의존성: `pandas`, `numpy`, `clickhouse-driver`

---

#### Story 3.3: 성과 시각화

**As a** 백테스트 개발자  
**I want to** 백테스트 결과를 그래프로 시각화할 수 있다  
**So that** 전략 성과를 직관적으로 이해할 수 있다

**Acceptance Criteria:**
- [ ] `BacktestVisualizer` 클래스 구현
  - 누적 수익률 그래프
  - Drawdown 그래프
  - 매수/매도 신호 표시
- [ ] 그래프 저장 (PNG, HTML)
- [ ] 성과 지표 테이블 출력
- [ ] 단위 테스트 작성

**Technical Notes:**
- `backtesting/visualizer.py`
- 의존성: `matplotlib`, `plotly`
- 저장 경로: `results/`

---

## Epic 4: Airflow Orchestration

**Epic Goal:** Airflow DAG를 구축하여 데이터 수집부터 Gold Layer까지 전체 파이프라인을 자동화한다.

**Business Value:** 수동 작업을 제거하고 안정적인 스케줄링으로 데이터 신선도를 보장합니다.

**Priority:** P0 (Critical)

### User Stories

#### Story 4.1: 데이터 수집 DAG 구현

**As a** 데이터 엔지니어  
**I want to** Airflow DAG로 데이터 수집을 스케줄링할 수 있다  
**So that** 매일 자동으로 주식 데이터를 수집한다

**Acceptance Criteria:**
- [ ] `daily_stock_collection` DAG 작성
  - 스케줄: 평일 18:00 (장 마감 후)
  - Task 1: `collect_kr_stocks` (KRX API 호출)
  - Task 2: `collect_us_stocks` (yfinance 호출)
  - Task 3: `save_to_bronze_kr` (Bronze Layer 저장)
  - Task 4: `save_to_bronze_us` (Bronze Layer 저장)
- [ ] Task 의존성 설정 (collect → save)
- [ ] 재시도 로직 (최대 3회, 5분 간격)
- [ ] 실패 시 이메일 알림
- [ ] Airflow UI에서 DAG 실행 확인

**Technical Notes:**
- `dags/daily_stock_collection.py`
- 의존성: `apache-airflow`

---

#### Story 4.2: 데이터 처리 DAG 구현

**As a** 데이터 엔지니어  
**I want to** Airflow DAG로 Bronze → Silver → Gold 파이프라인을 실행할 수 있다  
**So that** 수집된 데이터를 자동으로 처리하고 분석 가능한 형태로 변환한다

**Acceptance Criteria:**
- [ ] `bronze_to_gold_pipeline` DAG 작성
  - 스케줄: 평일 19:00 (수집 후 1시간)
  - Task 1: `bronze_to_silver` (Spark Job)
  - Task 2: `validate_silver` (Great Expectations)
  - Task 3: `silver_to_gold` (Spark Job)
  - Task 4: `load_to_clickhouse` (ClickHouse 로드)
- [ ] Task 의존성 설정 (순차 실행)
- [ ] ExternalTaskSensor로 수집 DAG 완료 대기
- [ ] 재시도 로직 및 알림
- [ ] Airflow UI에서 DAG 실행 확인

**Technical Notes:**
- `dags/bronze_to_gold_pipeline.py`
- 의존성: `apache-airflow`, `airflow.providers.apache.spark`

---

#### Story 4.3: Airflow 환경 설정 및 Docker Compose

**As a** 데이터 엔지니어  
**I want to** Docker Compose로 Airflow, Spark, ClickHouse를 실행할 수 있다  
**So that** 로컬 개발 환경을 쉽게 구축한다

**Acceptance Criteria:**
- [ ] `docker-compose.yml` 작성
  - Airflow (LocalExecutor)
  - Spark (Master + Worker)
  - ClickHouse
- [ ] 볼륨 마운트 설정 (dags, logs, data)
- [ ] 환경 변수 설정 (.env 파일)
- [ ] `docker-compose up` 실행 성공
- [ ] Airflow UI 접속 확인 (localhost:8080)
- [ ] Spark UI 접속 확인 (localhost:8081)
- [ ] ClickHouse 연결 확인

**Technical Notes:**
- `docker-compose.yml`
- `.env.example`
- 의존성: Docker, Docker Compose

---

## Epic 5: Data Quality & Monitoring

**Epic Goal:** 데이터 품질 검증 체계와 모니터링을 구축하여 파이프라인 안정성을 보장한다.

**Business Value:** 데이터 이상을 조기에 발견하고 파이프라인 신뢰성을 높입니다.

**Priority:** P1 (High)

### User Stories

#### Story 5.1: 로깅 체계 구축

**As a** 데이터 엔지니어  
**I want to** 구조화된 로깅을 적용할 수 있다  
**So that** 파이프라인 실행 상태를 추적하고 문제를 디버깅한다

**Acceptance Criteria:**
- [ ] 로깅 설정 파일 작성 (`logging.conf`)
- [ ] 구조화된 로그 포맷 (JSON)
  - event, timestamp, level, message, metadata
- [ ] 로그 레벨 설정 (INFO, WARNING, ERROR)
- [ ] 로그 파일 저장 (`logs/`)
- [ ] 로그 로테이션 설정 (일별, 최대 30일)
- [ ] 모든 주요 컴포넌트에 로깅 적용

**Technical Notes:**
- `config/logging.conf`
- 의존성: `logging`, `json`

---

#### Story 5.2: 데이터 수집 성공률 모니터링

**As a** 데이터 엔지니어  
**I want to** 데이터 수집 성공률을 추적할 수 있다  
**So that** API 장애나 수집 실패를 모니터링한다

**Acceptance Criteria:**
- [ ] `CollectionMetrics` 클래스 구현
  - 수집 시도 건수
  - 성공 건수
  - 실패 건수
  - 성공률 계산
- [ ] 메트릭 저장 (CSV 또는 SQLite)
- [ ] 일별 리포트 생성
- [ ] 성공률 90% 미만 시 경고 로그
- [ ] 단위 테스트 작성

**Technical Notes:**
- `monitoring/collection_metrics.py`
- 저장 경로: `metrics/collection_metrics.csv`

---

#### Story 5.3: 파이프라인 성능 모니터링

**As a** 데이터 엔지니어  
**I want to** 파이프라인 실행 시간을 측정할 수 있다  
**So that** 성능 병목을 식별하고 최적화한다

**Acceptance Criteria:**
- [ ] `PipelineMetrics` 클래스 구현
  - Bronze → Silver 실행 시간
  - Silver → Gold 실행 시간
  - ClickHouse 로드 시간
  - 전체 파이프라인 실행 시간
- [ ] 메트릭 저장 및 시각화
- [ ] 목표 시간 초과 시 경고 (10분 초과)
- [ ] 단위 테스트 작성

**Technical Notes:**
- `monitoring/pipeline_metrics.py`
- 의존성: `time`, `pandas`

---

#### Story 5.4: README 및 문서화

**As a** 프로젝트 관리자  
**I want to** 포괄적인 README와 문서를 작성할 수 있다  
**So that** 다른 개발자가 프로젝트를 이해하고 실행할 수 있다

**Acceptance Criteria:**
- [ ] README.md 작성
  - 프로젝트 개요
  - 주요 기능 및 특징
  - 시스템 아키텍처 다이어그램
  - 기술 스택
  - 디렉토리 구조
  - 로컬 실행 방법
  - 환경 변수 설정 (.env.example)
  - 테스트 방법
  - 기여 가이드
- [ ] 코드 주석 및 Docstring 작성
- [ ] API 문서 (추후 Swagger)
- [ ] 블로그 포스팅 계획

**Technical Notes:**
- `README.md`
- `.env.example`
- 참고: PRD Success Criteria

---

## Summary

### Epic Overview

| Epic | Stories | Priority | Estimated Duration |
|------|---------|----------|-------------------|
| Epic 1: Data Collection | 3 | P0 | 1 week |
| Epic 2: Data Processing | 5 | P0 | 3 weeks |
| Epic 3: Backtesting Framework | 3 | P0 | 2 weeks |
| Epic 4: Airflow Orchestration | 3 | P0 | 2 weeks |
| Epic 5: Data Quality & Monitoring | 4 | P1 | 2 weeks |

**Total Stories:** 18  
**Total Duration:** 10 weeks (MVP)

### Implementation Order

**Sprint 1 (Week 1-2): Data Collection Infrastructure**
- Story 1.1: KRX API 연동
- Story 1.2: yfinance API 연동
- Story 1.3: Bronze Layer 저장소

**Sprint 2 (Week 3-4): Data Processing Pipeline**
- Story 2.1: Bronze → Silver 변환
- Story 2.2: 데이터 품질 검증
- Story 2.3: 기술 지표 생성

**Sprint 3 (Week 5-6): Gold Layer & ClickHouse**
- Story 2.4: Silver → Gold 변환
- Story 2.5: ClickHouse 스키마 및 로드

**Sprint 4 (Week 7-8): Backtesting Framework**
- Story 3.1: Strategy Interface
- Story 3.2: Backtest Engine
- Story 3.3: 성과 시각화

**Sprint 5 (Week 9-10): Orchestration & Monitoring**
- Story 4.1: 데이터 수집 DAG
- Story 4.2: 데이터 처리 DAG
- Story 4.3: Docker Compose 환경
- Story 5.1-5.4: 모니터링 및 문서화

### Next Steps

1. **Sprint Planning**: Sprint 1 스토리 상세 계획
2. **환경 설정**: 개발 환경 구축 (Python, Docker, IDE)
3. **Story 1.1 시작**: KRX API 연동부터 구현 시작
4. **Git Repository**: GitHub 저장소 생성 및 초기 커밋

---

**Document Version:** 1.0  
**Last Updated:** 2025-12-12  
**Status:** Ready for Implementation
