# BMAD PROJECT BRIEF: Stock Data Automation + Backtesting System

## 1. 프로젝트 개요
- 목적: 주식 시장 데이터를 자동 수집/저장/가공하여 반복 가능한 백테스트 환경을 구축한다.
- 범위: 데이터 수집 → ETL → 전략 정의 → 백테스트 → 리포트 생성
- 언어: Python
- 스택 후보:
  - 데이터 수집: requests, yfinance, BeautifulSoup
  - ETL: pandas, polars
  - 저장: parquet or DuckDB
  - 백테스트: 자체 엔진 or backtesting.py
  - 자동화: Github Actions or Prefect

## 2. 요구사항 정의
### 필수 기능
1. 특정 종목의 일봉/분봉 데이터 자동 수집
2. 수집 데이터 중복 제거 및 정제
3. 기술 지표(feature) 생성 (SMA, EMA, RSI 등)
4. 전략별 백테스트 실행
5. 성과 분석 지표 계산 (CAGR, MDD, Sharpe)
6. 그래프 생성 및 리포트

### 확장 기능
- 뉴스/공시 기반 감성 분석
- 실시간 시세 기반 트레이딩 봇
- 종목 스크리너

## 3. 산출물
- collectors 모듈
- pipeline 모듈
- backtesting 엔진
- reports 모듈
- main.py 실행 CLI
- markdown 기반 프로젝트 문서

## 4. BMAD AI Assistance Goals
- 코드 스캐폴딩 생성
- 설계 리뷰
- 함수별 테스트 코드 자동 생성
- 백테스트 엔진 구조 최적화
- 전략 코드 자동 리팩토링