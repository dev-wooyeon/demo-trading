# Clean Architecture & DDD Structure

## Module Organization

```
modules/
├── domain/                    # 도메인 계층 (비즈니스 로직)
│   ├── stock/                 # Stock 도메인
│   │   ├── entities.py        # Stock, DailyStockData 엔티티
│   │   └── repositories.py    # Repository 인터페이스
│   ├── backtest/              # Backtest 도메인 (추후)
│   └── shared/                # 공유 도메인 (추후)
│
├── application/               # 애플리케이션 계층 (유스케이스)
│   ├── data_collection/       # 데이터 수집 유스케이스
│   │   └── collect_stock_data.py
│   ├── data_processing/       # 데이터 처리 (추후)
│   └── backtesting/           # 백테스트 (추후)
│
├── infrastructure/            # 인프라 계층 (외부 시스템)
│   ├── api/                   # 외부 API 클라이언트
│   │   └── krx_client.py      # KRX API
│   ├── storage/               # 저장소 구현
│   │   └── bronze_repository.py
│   └── orchestration/         # Airflow (추후)
│
└── shared/                    # 공유 모듈
    ├── common/                # 공통 유틸리티
    │   └── rate_limiter.py
    └── config/                # 설정 (추후)
```

## Dependency Rules (Clean Architecture)

```
┌─────────────────────────────────────┐
│         Infrastructure              │
│  (API Clients, Repositories)        │
│  - KRXApiClient                     │
│  - BronzeLayerRepository            │
└──────────────┬──────────────────────┘
               │ depends on
               ↓
┌─────────────────────────────────────┐
│          Application                │
│  (Use Cases, Services)              │
│  - CollectStockDataUseCase          │
└──────────────┬──────────────────────┘
               │ depends on
               ↓
┌─────────────────────────────────────┐
│            Domain                   │
│  (Entities, Value Objects)          │
│  - Stock, StockPrice                │
│  - DailyStockData                   │
│  - IStockRepository (interface)     │
└─────────────────────────────────────┘
```

**핵심 원칙:**
- Domain은 **어떤 것에도 의존하지 않음** (순수 비즈니스 로직)
- Application은 Domain에만 의존
- Infrastructure는 Domain 인터페이스를 구현

## Key Components

### Domain Layer

**Stock Entity (Aggregate Root):**
```python
@dataclass
class Stock:
    id: StockId
    name: str
    sector: Optional[str]
```

**Value Objects:**
```python
@dataclass(frozen=True)
class StockId:
    ticker: str
    market: str

@dataclass(frozen=True)
class StockPrice:
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: int
```

**Repository Interface (Dependency Inversion):**
```python
class IDailyStockDataRepository(ABC):
    @abstractmethod
    def save_batch(self, data: List[DailyStockData]) -> None:
        pass
```

### Application Layer

**Use Case:**
```python
class CollectStockDataUseCase:
    def __init__(
        self,
        api_client: KRXApiClient,
        repository: IDailyStockDataRepository
    ):
        # Dependency Injection
        
    def execute(self, tickers, start_date, end_date):
        # Orchestrate workflow
```

### Infrastructure Layer

**API Client:**
```python
class KRXApiClient:
    def fetch_daily_data(...) -> List[DailyStockData]:
        # Returns domain entities
```

**Repository Implementation:**
```python
class BronzeLayerRepository(IDailyStockDataRepository):
    def save_batch(self, data: List[DailyStockData]):
        # Implements domain interface
        # Saves to Parquet files
```

## Benefits

1. **독립적 배포**: 각 모듈을 독립적으로 배포 가능
2. **테스트 용이성**: Domain은 외부 의존성 없이 테스트
3. **유연성**: Infrastructure 변경 시 Domain/Application 영향 없음
4. **명확한 책임**: 각 계층의 역할이 명확

## Next Steps

- [ ] yfinance API Client 추가
- [ ] Silver/Gold Layer Repository 구현
- [ ] Backtest Domain 설계
- [ ] Integration Tests 작성
