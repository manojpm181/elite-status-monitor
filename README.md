## **Elite Status Monitor**

A production-grade async status monitoring system built with modern backend engineering practices.

Designed to monitor external service health (OpenAI, AWS, Stripe, etc.) with efficient change detection and real-time observability.

## Key Features

- Async event-driven architecture (asyncio)
- Conditional HTTP requests (ETag / If-None-Match)
- Hash-based change detection (no duplicate alerts)
- Retry with exponential backoff (tenacity)
- Structured JSON logging
- Prometheus metrics endpoint
- Dockerized for production deployment
- Scalable provider architecture
- Observability-ready design

## Architecture
![alt text](image.png)
## **Tech Stack**

1. Python 3.11
2. asyncio
3. httpx (async)
4. tenacity (retry)
5. prometheus-client
6. Docker

## **Project Structure**
	elite-status-monitor/
	│
	├── app/
	│   ├── core/
	│   │   └── engine.py
	│   │
	│   ├── providers/
	│   │   ├── base.py
	│   │   └── openai.py
	│   │
	│   ├── infrastructure/
	│   │   ├── http_client.py
	│   │   ├── state_store.py
	│   │   └── retry.py
	│   │
	│   ├── observability/
	│   │   ├── logging.py
	│   │   └── metrics.py
	│
	├── config.py
	├── main.py
	├── requirements.txt
	└── Dockerfile
**How It Works** :
Monitoring engine runs asynchronously
- Each provider:
	- Sends conditional request using ETag
	- Parses incidents
	- Computes content hash
- If data changed:
	- Logs incident
	- Updates metrics
	- Prometheus scrapes /metrics
	- Efficient and scalable to 100+ providers.

### **Run Locally**
Install

	pip install -r requirements.txt
Run

	python main.py

Metrics:

	http://localhost:8000/metrics
## **Docker Deployment**

Build

	docker build -t elite-monitor .
Run

	docker run -d \
	--name elite-monitor \
	-p 8000:8000 \
	--restart unless-stopped \
	elite-monitor
Prometheus Integration

Add to** prometheus.yml**

scrape_configs:
  - job_name: 'elite-monitor'
    static_configs:
      - targets: ['localhost:8000']
Supported Providers

- OpenAI Status (implemented)
- Easily extendable for:
	- AWS
	- Stripe
	- Cloudflare
	- GCP

## **Author**
Manoj P M
manojpoojari1511@gmail.com
