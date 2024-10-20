# DIFC Streaming Fraud Detector

Real-time FinTech streaming engine for detecting anomalies in credit card transactions.

## Architecture

```mermaid
graph TD
    A[Go Gateway /api/v1/ingest] -->|Kafka Topic: tx_ingest| B(Apache Kafka)
    B --> C[PyFlink Streaming Engine]
    C -->|Micro-batched Isolation Forest| D{Fraud?}
    D -->|Yes| E[Kafka Topic: alerts]
    D -->|No| F[Cassandra: tx_logs]
    E --> G[Vue.js Dashboard Websocket]
```

## Deployment

Use `docker-compose up -d` to spin up the local infra.
