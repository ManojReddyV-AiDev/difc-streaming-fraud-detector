# DIFC Streaming Fraud Detector

Real-time FinTech streaming engine for detecting anomalies in credit card transactions.

## Architecture

```mermaid
graph TD
    A[Go Gateway] -->|Kafka Topic: tx_ingest| B(Apache Kafka)
    B --> C[PyFlink Streaming Engine]
    C -->|Isolation Forest| D{Fraud?}
    D -->|Yes| E[Kafka Topic: alerts]
    D -->|No| F[Cassandra: tx_logs]
```
