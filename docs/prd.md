---
stepsCompleted: [1, 2, 3]
inputDocuments:
  - /Users/noah/workspace/personal/demo-trading/plan.md
documentCounts:
  briefs: 0
  research: 0
  brainstorming: 0
  projectDocs: 1
workflowType: 'prd'
lastStep: 0
project_name: 'demo-trading'
user_name: 'Noah'
date: '2025-12-11T11:33:55+09:00'
---

# Product Requirements Document - demo-trading

**Author:** Noah
**Date:** 2025-12-11T11:33:55+09:00

## Executive Summary

**Stock Data Automation + Backtesting System**은 주식 시장 데이터를 자동으로 수집, 저장, 가공하여 반복 가능한 백테스트 환경을 제공하는 데이터 엔지니어링 플랫폼입니다.

**해결하는 문제:**
트레이딩 전략을 검증하기 위해서는 신뢰할 수 있는 과거 데이터와 일관된 백테스팅 환경이 필요합니다. 현재는 데이터 수집부터 전략 검증까지의 파이프라인이 수동적이고 재현성이 보장되지 않습니다.

**타겟 사용자:**
개인 사용자 (데이터 엔지니어링 역량 습득을 목적으로 하는 학습 프로젝트)

**비전:**
한국과 미국 주식 시장의 관심 종목 데이터를 데이터 레이크 기반 다층 아키텍처로 처리하여, 어떤 트레이딩 전략이든 신뢰할 수 있는 환경에서 백테스트할 수 있는 범용 프레임워크를 제공합니다.

### What Makes This Special

**1. 데이터 레이크 기반 다층 아키텍처 (Bronze-Silver-Gold 패턴)**

현대적인 데이터 엔지니어링 베스트 프랙티스를 적용한 3계층 아키텍처:

- **Bronze Layer (Raw Zone)**: 국내/해외 주식 원시 데이터를 parquet 형식으로 데이터 레이크에 저장
  - 국내: KRX/네이버금융 API
  - 해외: yfinance API
  - 원시 데이터 보존으로 언제든 재처리 가능

- **Silver Layer (Cleaned Zone)**: Spark 배치 처리로 데이터 정제
  - 중복 제거 및 null 처리
  - 스키마 정규화
  - 데이터 품질 검증 (Great Expectations)
  - 이상치 탐지 (음수, 0, 급등락)

- **Gold Layer (Analytics Zone)**: 스타 스키마로 모델링된 분석용 데이터 마트
  - ClickHouse에 국내/해외 별도 마트 구성
  - Fact Table: 일봉/분봉 가격 데이터
  - Dimension Tables: 종목, 날짜, 시장, 섹터
  - 관심 종목만 필터링하여 쿼리 최적화

**2. 프로덕션급 데이터 엔지니어링 스택**

- **Airflow**: DAG 기반 워크플로우 오케스트레이션
  - 데이터 수집 스케줄링
  - Bronze → Silver → Gold 레이어 간 의존성 관리
  - 실패 시 재시도 및 알림

- **Spark**: 대용량 배치 처리 엔진
  - 레이어 간 데이터 변환
  - 기술 지표 생성 (SMA, EMA, RSI 등)
  - 분산 처리로 확장 가능

- **ClickHouse**: 시계열 OLAP 데이터베이스
  - 컬럼형 저장으로 분석 쿼리 최적화
  - 파티셔닝 전략으로 대용량 데이터 관리
  - 백테스트 실행 시 빠른 데이터 조회

**3. 데이터 품질과 재현성에 대한 엄격한 보장**

**품질 검증 포인트:**
- Bronze → Silver: 스키마 검증, 중복 탐지, 날짜/시간 형식 검증, 가격 이상치 체크
- Silver → Gold: 스타 스키마 무결성 검증, Fact/Dimension 조인 테스트, 데이터 완전성 체크

**재현성 보장:**
- Bronze 레이어에 원시 데이터 영구 보존
- 각 레이어에 처리 타임스탬프 메타데이터 저장
- 백테스트 실행 시 사용한 데이터 버전 기록
- Airflow DAG로 관리되는 일관된 파이프라인

**4. 범용 전략 프레임워크 (Strategy Pattern)**

전략을 Python 클래스로 정의하여 플러그인 방식으로 추가할 수 있는 확장 가능한 아키텍처:
- 표준 인터페이스로 전략 구현
- 동일한 데이터 기반 위에서 다양한 전략 테스트
- 전략 간 성과 비교 및 분석

### 학습 목표

이 프로젝트를 통해 습득할 데이터 엔지니어링 역량:

1. **데이터 레이크 아키텍처**: Bronze-Silver-Gold 레이어 패턴 설계 및 구현
2. **스타 스키마 모델링**: 차원 모델링 (Fact/Dimension 테이블 설계)
3. **Spark ETL 파이프라인**: 레이어 간 데이터 변환 및 배치 처리 최적화
4. **ClickHouse OLAP**: 시계열 데이터 파티셔닝 및 분석 쿼리 최적화
5. **Airflow 오케스트레이션**: 복잡한 DAG 의존성 관리 및 스케줄링
6. **데이터 품질 보증**: Great Expectations를 활용한 데이터 검증 체계

## Project Classification

**Technical Type:** Data Pipeline + Developer Tool  
**Domain:** Fintech (금융 기술)  
**Complexity:** High  
**Project Context:** Greenfield - 새 프로젝트

**분류 근거:**
- **Data Pipeline**: 데이터 레이크 기반 Bronze-Silver-Gold 아키텍처
- **Developer Tool**: 재사용 가능한 백테스팅 프레임워크 및 전략 플러그인 시스템
- **Fintech Domain**: 주식 시장 데이터 처리 및 트레이딩 전략 검증
- **High Complexity**: 금융 데이터의 정확성, 시계열 데이터 처리, 백테스트 신뢰성, 다층 아키텍처 통합

**기술 스택:**
- **오케스트레이션**: Apache Airflow
- **데이터 처리**: Apache Spark
- **저장소**: ClickHouse (Gold Layer), Parquet Files (Bronze/Silver Layer)
- **데이터 수집**: yfinance (미국 주식), KRX/네이버금융 API (한국 주식)
- **데이터 품질**: Great Expectations
- **언어**: Python

**아키텍처 플로우:**

```
Airflow DAG 트리거
    ↓
┌─────────────────────────────────┐
│   데이터 수집 (스케줄링)           │
│  ├─ 국내 주식 (KRX/네이버금융)    │
│  └─ 해외 주식 (yfinance)         │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│   Bronze Layer (Raw Zone)       │
│   - Parquet 파일로 저장          │
│   - 원시 데이터 보존              │
└─────────────────────────────────┘
    ↓
    Spark 배치 처리
    ↓
┌─────────────────────────────────┐
│   Silver Layer (Cleaned Zone)   │
│   - 중복 제거 및 정제             │
│   - 스키마 정규화                 │
│   - 품질 검증                     │
└─────────────────────────────────┘
    ↓
    Spark 배치 처리
    ↓
┌─────────────────────────────────┐
│   Gold Layer (Analytics Zone)   │
│   ClickHouse 스타 스키마          │
│  ├─ 국내 주식 마트                │
│  │  ├─ Fact: 일봉/분봉           │
│  │  └─ Dim: 종목/날짜/시장       │
│  └─ 해외 주식 마트                │
│     ├─ Fact: 일봉/분봉           │
│     └─ Dim: 종목/날짜/시장       │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│   백테스트 엔진                   │
│   - Strategy Pattern 기반        │
│   - 전략별 실행                   │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│   성과 분석 & 리포트              │
│   - CAGR, MDD, Sharpe           │
│   - 그래프 생성                   │
└─────────────────────────────────┘
```

**MVP 범위:**
1. 관심 종목의 일봉/분봉 데이터 자동 수집 (한국/미국 주식, 무료 소스)
2. Bronze-Silver-Gold 레이어 구축 및 데이터 품질 검증
3. 기술 지표 생성 (SMA, EMA, RSI 등)
4. Strategy Pattern 기반 백테스트 프레임워크
5. 성과 분석 지표 계산 (CAGR, MDD, Sharpe)
6. 그래프 생성 및 리포트

## Success Criteria

### User Success (학습 성공)

이 프로젝트는 데이터 엔지니어링 역량 습득을 목적으로 하므로, 사용자 성공은 곧 학습 성공을 의미합니다.

**학습 목표 달성 기준:**

1. **Airflow DAG 설계 및 운영 경험**
   - ✅ 데이터 수집 DAG 작성 및 스케줄링 설정
   - ✅ Bronze → Silver → Gold 레이어 간 의존성 관리
   - ✅ 실패 시 재시도 로직 및 알림 설정
   - ✅ Airflow UI에서 DAG 실행 모니터링

2. **Spark 배치 처리 및 최적화 경험**
   - ✅ Parquet 파일 읽기/쓰기 구현
   - ✅ DataFrame API를 활용한 데이터 변환
   - ✅ 기술 지표 생성 로직 구현 (SMA, EMA, RSI)
   - ✅ 파티셔닝 전략 적용

3. **ClickHouse 스타 스키마 구현 및 쿼리 최적화**
   - ✅ Fact/Dimension 테이블 설계
   - ✅ 파티셔닝 키 설정 (날짜 기준)
   - ✅ 백테스트용 분석 쿼리 작성
   - ✅ 쿼리 성능 측정 및 최적화

4. **데이터 품질 검증 체계 구축**
   - ✅ Great Expectations를 활용한 스키마 검증
   - ✅ 데이터 이상치 탐지 로직 구현
   - ✅ 품질 검증 실패 시 알림 설정

5. **백테스트 프레임워크 구현**
   - ✅ Strategy Pattern 기반 인터페이스 설계
   - ✅ 최소 1개 이상의 샘플 전략 구현
   - ✅ 성과 분석 지표 계산 (CAGR, MDD, Sharpe)
   - ✅ 백테스트 결과 시각화 (그래프 생성)

6. **전체 파이프라인 자동화**
   - ✅ 데이터 수집부터 백테스트까지 end-to-end 자동 실행
   - ✅ 스케줄링된 작업이 안정적으로 동작
   - ✅ 로그 및 모니터링 체계 구축

**"성공했다!"라고 느끼는 순간:**
- Airflow에서 DAG가 자동으로 실행되고 성공하는 것을 확인했을 때
- ClickHouse에서 쿼리가 1초 이내에 응답하는 것을 체감했을 때
- 백테스트를 실행해서 전략 성과 그래프가 생성되는 것을 확인했을 때
- 전체 파이프라인이 하루 동안 자동으로 돌아가는 것을 확인했을 때

### Business Success (포트폴리오 목표)

**GitHub Public Repository:**
- ✅ 시크릿 값 숨김 처리 완료 (.env, .gitignore 설정)
- ✅ 포괄적인 README.md 작성 완료
- ✅ 코드 품질 및 문서화 수준이 포트폴리오로 제시 가능한 수준

**README.md 필수 항목:**
1. **프로젝트 개요**: 존재 이유, 해결하는 문제
2. **주요 기능 및 특징**: Bronze-Silver-Gold 아키텍처, 스타 스키마, 백테스트 프레임워크
3. **시스템 아키텍처 개요**: 아키텍처 다이어그램 포함
4. **기술 스택**: Airflow, Spark, ClickHouse, Great Expectations, Python
5. **디렉토리 구조**: 프로젝트 구조 설명
6. **로컬 실행 방법**: 환경 설정 및 실행 가이드
7. **환경 변수 / 설정 값 정리**: .env.example 제공
8. **API 문서**: Swagger 도입 (추후)
9. **테스트 방법**: 단위 테스트, 통합 테스트 실행 방법
10. **배포 방식**: Git Flow 전략
11. **기여 가이드**: 브랜치 전략, 커밋 컨벤션, 코드 리뷰 가이드

**블로그 포스팅:**
- ✅ 프로젝트 개발 과정 및 학습 내용 정리
- ✅ 기술적 도전 과제 및 해결 방법 공유
- ✅ 성과 강조 (처리한 데이터 규모, 파이프라인 성능, 아키텍처 복잡도)
- ✅ GitHub README에 블로그 포스팅 링크 첨부

**측정 가능한 성과:**
- GitHub Stars/Forks 수 (커뮤니티 반응)
- 블로그 포스팅 조회수
- 이력서/포트폴리오에 활용 가능한 수준의 프로젝트 완성도

### Technical Success

**1. 데이터 수집 및 저장**

**데이터 규모:**
- **1차 목표 (API 제한 고려)**: ETF 포트폴리오 기반 국내/해외 대기업 각 10개 종목
  - 국내: KOSPI 대표 종목 10개 (삼성전자, SK하이닉스, NAVER 등)
  - 해외: S&P 500 대표 종목 10개 (AAPL, MSFT, GOOGL 등)
- **2차 목표 (확장)**: API 제한 내에서 전체 시장 데이터 수집 (요청 간 딜레이 적용)

**과거 데이터:**
- 최근 1년치 일봉 데이터 (약 250 거래일)
- 분봉 데이터는 선택적 (저장소 용량 고려)

**API 제한 준수:**
- yfinance: 요청 간 200-500ms 딜레이 적용, 하루 48,000 requests 이내
- KRX 공공데이터: 개발 계정 10,000건/day 이내, 필요 시 운영 계정 신청

**데이터 품질:**
- Bronze Layer: 원시 데이터 100% 보존
- Silver Layer: 중복 제거율 100%, null 값 처리율 100%
- Gold Layer: 스키마 무결성 100%, Fact/Dimension 조인 성공률 100%

**2. 백테스트 성능**

**성능 목표:**
- **1년치 데이터 (1천만 건 기준) 백테스트 실행 시간: 1초 이내**
- ClickHouse 쿼리 응답 시간: 평균 100ms 이내
- Spark 배치 처리 시간: Bronze → Silver → Gold 전체 파이프라인 10분 이내

**성능 측정 방법:**
- 백테스트 실행 시간 로깅
- ClickHouse 쿼리 프로파일링
- Spark UI를 통한 작업 성능 모니터링

**3. 파이프라인 안정성**

**자동화 성공률:**
- Airflow DAG 실행 성공률: 95% 이상
- 데이터 수집 성공률: 90% 이상 (API 장애 제외)
- 데이터 품질 검증 통과율: 100%

**장애 복구:**
- 실패 시 자동 재시도 (최대 3회)
- 실패 알림 (이메일 또는 Slack)
- 수동 재실행 가능한 구조

**4. 코드 품질**

**테스트 커버리지:**
- 단위 테스트 커버리지: 70% 이상
- 핵심 로직 (전략, 지표 계산) 테스트 커버리지: 90% 이상

**코드 스타일:**
- PEP 8 준수
- Type hints 적용
- Docstring 작성

**5. 보안 및 설정 관리**

**시크릿 관리:**
- API 키, DB 비밀번호 등 환경 변수로 관리 (.env)
- .gitignore에 시크릿 파일 등록
- .env.example 제공

**설정 파일:**
- Airflow 설정 (airflow.cfg)
- Spark 설정 (spark-defaults.conf)
- ClickHouse 설정 (config.xml)

### Measurable Outcomes

**3개월 후 (MVP 완성):**
- ✅ 국내/해외 각 10개 종목, 1년치 데이터 수집 완료
- ✅ Bronze-Silver-Gold 레이어 구축 완료
- ✅ 백테스트 프레임워크 구현 및 1개 이상 전략 테스트 완료
- ✅ GitHub Public Repository 공개
- ✅ README.md 작성 완료
- ✅ 블로그 포스팅 1편 이상 작성

**6개월 후 (확장 및 최적화):**
- ✅ 전체 시장 데이터 수집 확장 (API 제한 내)
- ✅ 백테스트 성능 최적화 (1천만 건 1초 이내 달성)
- ✅ 추가 전략 3개 이상 구현
- ✅ Swagger API 문서 도입
- ✅ 블로그 포스팅 시리즈 완성 (3편 이상)

**12개월 후 (포트폴리오 활용):**
- ✅ 이력서/포트폴리오에 프로젝트 등재
- ✅ 기술 면접에서 프로젝트 설명 가능
- ✅ GitHub Stars 10개 이상
- ✅ 블로그 포스팅 누적 조회수 1,000회 이상

## Product Scope

### MVP - Minimum Viable Product

**목표: ASAP (As Soon As Possible)**

**핵심 기능:**

1. **데이터 수집 파이프라인**
   - Airflow DAG로 스케줄링된 데이터 수집
   - 국내 10개 종목 (KRX 공공데이터 API)
   - 해외 10개 종목 (yfinance)
   - 최근 1년치 일봉 데이터
   - API Rate Limit 준수 (딜레이 적용)

2. **Bronze Layer (Raw Zone)**
   - Parquet 파일로 원시 데이터 저장
   - 로컬 파일시스템 또는 MinIO
   - 데이터 수집 타임스탬프 메타데이터

3. **Silver Layer (Cleaned Zone)**
   - Spark 배치 처리로 데이터 정제
   - 중복 제거, null 처리
   - 스키마 정규화
   - Great Expectations 품질 검증

4. **Gold Layer (Analytics Zone)**
   - ClickHouse 스타 스키마 구현
   - Fact Table: 일봉 가격 데이터
   - Dimension Tables: 종목, 날짜, 시장
   - 국내/해외 별도 마트

5. **백테스트 프레임워크**
   - Strategy Pattern 기반 인터페이스
   - 샘플 전략 1개 (예: 이동평균 크로스오버)
   - 성과 분석 지표 계산 (CAGR, MDD, Sharpe)
   - 결과 시각화 (matplotlib/plotly)

6. **기술 지표 생성**
   - SMA (Simple Moving Average)
   - EMA (Exponential Moving Average)
   - RSI (Relative Strength Index)

7. **모니터링 및 로깅**
   - Airflow UI를 통한 DAG 모니터링
   - 파이프라인 실행 로그
   - 데이터 품질 검증 결과 로그

8. **문서화**
   - README.md (필수 항목 포함)
   - .env.example
   - 코드 주석 및 Docstring

**제외 사항 (MVP 이후):**
- 분봉 데이터 수집
- 실시간 데이터 스트리밍
- 웹 UI/대시보드
- 다중 전략 비교 기능
- 자동 트레이딩 봇

### Growth Features (Post-MVP)

**MVP 완성 후 추가할 기능:**

1. **데이터 확장**
   - 전체 시장 데이터 수집 (API 제한 내)
   - 분봉 데이터 수집
   - 과거 데이터 확장 (5년, 10년)

2. **추가 전략 구현**
   - 볼린저 밴드 전략
   - MACD 전략
   - 모멘텀 전략
   - 다중 전략 비교 기능

3. **성능 최적화**
   - ClickHouse 파티셔닝 최적화
   - Spark 작업 튜닝
   - 캐싱 전략 적용

4. **웹 UI/대시보드**
   - Streamlit 또는 Dash를 활용한 대시보드
   - 백테스트 결과 시각화
   - 전략 성과 비교

5. **API 문서화**
   - Swagger/OpenAPI 도입
   - REST API 엔드포인트 제공

6. **고급 데이터 품질 검증**
   - 데이터 드리프트 탐지
   - 이상치 자동 보정
   - 데이터 버전 관리

7. **알림 시스템**
   - Slack/Discord 알림 통합
   - 백테스트 결과 자동 리포트

### Vision (Future)

**장기적으로 구현하고 싶은 기능:**

1. **실시간 트레이딩 시뮬레이션**
   - 실시간 시세 기반 백테스트
   - Paper Trading (모의 투자)

2. **머신러닝 기반 전략**
   - 예측 모델 통합
   - 강화학습 기반 전략

3. **뉴스/공시 감성 분석**
   - 뉴스 데이터 수집
   - NLP 기반 감성 분석
   - 전략에 감성 지표 통합

4. **종목 스크리너**
   - 조건 기반 종목 필터링
   - 자동 포트폴리오 구성

5. **멀티 클라우드 배포**
   - AWS/GCP/Azure 배포
   - Kubernetes 오케스트레이션
   - 분산 처리 확장

6. **커뮤니티 기능**
   - 전략 공유 플랫폼
   - 백테스트 결과 공유
   - 오픈소스 기여자 모집
