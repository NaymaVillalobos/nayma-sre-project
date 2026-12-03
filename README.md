# Nayma SRE Project

## Reliable Appointment Platform

**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy  
**Version:** 1.0.0

---

## Project Overview

Nayma SRE Project is a Site Reliability Engineering
demonstration built around an appointment booking API.

The project demonstrates practical reliability,
observability, automation, incident response,
and resilience engineering concepts.

The application allows users to create, retrieve,
list, and cancel appointments.

---

## Key SRE Capabilities

- Python Flask REST API
- Docker containerization
- Kubernetes deployment configuration
- Health and readiness checks
- Prometheus metrics
- Grafana dashboards
- OpenTelemetry distributed tracing
- Synthetic monitoring
- SLI and SLO definition
- Error budget management
- Incident response runbooks
- Blameless postmortem
- Chaos Engineering experiment design
- GitHub Actions CI pipeline

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| Flask | REST API |
| SQLite | Demonstration database |
| Docker | Containerization |
| Kubernetes | Container orchestration configuration |
| Prometheus | Metrics and alerting |
| Grafana | Monitoring dashboards |
| OpenTelemetry | Distributed tracing |
| Pytest | Automated testing |
| Ruff | Code quality |
| Bandit | Security analysis |
| GitHub Actions | Continuous Integration |

---

## Architecture

```text
User
 |
 v
Nayma Booking API (Flask)
 |
 +---- SQLite Database
 |
 +---- /metrics
 |        |
 |        v
 |    Prometheus
 |        |
 |        v
 |      Grafana
 |
 +---- OpenTelemetry
          |
          v
     OTEL Collector
```

The local demonstration uses Docker Compose.

Kubernetes manifests are provided for a
separate orchestration environment.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Application health |
| GET | `/ready` | Application readiness |
| GET | `/appointments` | List appointments |
| POST | `/appointments` | Create an appointment |
| GET | `/appointments/<id>` | Retrieve an appointment |
| DELETE | `/appointments/<id>` | Cancel an appointment |
| GET | `/metrics` | Prometheus metrics |

---

## Running the Project

### Prerequisites

- Docker
- Docker Compose
- Python 3.12
- Git

### Clone the Repository

```bash
git clone https://github.com/NaymaVillalobos/nayma-sre-project.git
cd nayma-sre-project
```

### Configure Grafana Password

```bash
read -s -p "Grafana password: " GRAFANA_ADMIN_PASSWORD; echo
export GRAFANA_ADMIN_PASSWORD
```

### Start Services

```bash
docker compose up -d --build
```

### Check Containers

```bash
docker compose ps
```

### Stop Services

```bash
docker compose down
```

Do not use `docker compose down -v` unless you
intentionally want to remove persistent Docker volumes.

---

## Service URLs

| Service | Local URL |
|---|---|
| Booking API | http://localhost:8080 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

OpenTelemetry Collector receives traces through
OTLP ports 4317 and 4318.

---

## Testing

Install dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run automated tests:

```bash
pytest -v
```

Check code quality:

```bash
ruff check app synthetic
```

Run security analysis:

```bash
bandit -r app -x app/tests
```

Validate Python syntax:

```bash
python -m compileall app synthetic
```

---

## Synthetic Monitoring

The project includes two synthetic tests.

### Health Check

```bash
python synthetic/health-check.py
```

### Booking Journey

```bash
python synthetic/booking-journey.py
```

The booking journey validates:

1. Appointment creation.
2. Appointment retrieval.
3. Appointment cancellation.
4. Cancellation verification.

---

## Kubernetes

Kubernetes manifests are located in:

```text
kubernetes/
```

Validate the configuration:

```bash
kubectl kustomize kubernetes/
```

The configuration includes:

- Namespace
- ConfigMap
- Deployment
- Service
- Horizontal Pod Autoscaler
- Startup, liveness, and readiness probes
- Resource requests and limits
- Rolling update strategy

The manifests have been validated with Kustomize.

A live Kubernetes deployment has not yet been tested.

---

## Monitoring and Observability

### Prometheus

Prometheus collects application metrics from:

```text
/metrics
```

The monitoring configuration includes alerts for:

- ApplicationDown
- HighErrorRate
- HighLatency

### Grafana

The dashboard is named:

**Nayma SRE Service Health Dashboard**

It contains six panels:

1. Service Status
2. Requests per Second
3. HTTP Error Rate
4. API Latency p95
5. Appointments Created
6. Service Availability

Dashboard configuration:

```text
monitoring/grafana/dashboards/nayma-sre-dashboard.json
```

### OpenTelemetry

OpenTelemetry provides HTTP request tracing.

The Collector receives traces using OTLP
and exports them to its logs for demonstration.

---

## Reliability Objectives

| SLI | SLO |
|---|---|
| API Availability | 99.9% over 30 days |
| Appointment Creation | 99.5% over 30 days |
| GET Latency | 95% below 500 ms |
| POST Latency | 95% below 800 ms |
| HTTP 5xx Error Rate | Below 1% |

A 99.9% availability target over 30 days
corresponds to a theoretical downtime equivalent
of approximately 43.2 minutes.

These are proposed academic objectives,
not verified production SLO achievements.

For details, see:

[SLI, SLO and Error Budget](docs/sli-slo-error-budget.md)

---

## Incident Management

The project includes four operational runbooks:

- [Application Down](runbooks/application-down.md)
- [High Error Rate](runbooks/high-error-rate.md)
- [High Latency](runbooks/high-latency.md)
- [Pod Unavailable](runbooks/pod-unavailable.md)

A simulated postmortem is available:

[Booking Latency Incident](postmortems/booking-latency-incident.md)

The postmortem is a training scenario
and does not represent a real production incident.

---

## Chaos Engineering

The project includes a documented Kubernetes
pod failure experiment.

[Pod Failure Experiment](chaos/pod-failure-experiment.md)

The experiment is currently planned but has
not been executed because no Kubernetes
cluster context was available.

---

## CI Pipeline

GitHub Actions automatically validates:

- Python compilation
- Ruff
- Pytest
- Bandit
- Docker image build
- Kubernetes Kustomize rendering

Workflow:

```text
.github/workflows/ci.yml
```

The initial CI run completed successfully.

---

## Validation Evidence

The project validation results are documented in:

[Validation Report](VALIDATION_REPORT.md)

The report distinguishes completed validations
from tests that have not yet been executed.

---

## Known Limitations

- SQLite is intended for demonstration purposes.
- Database storage is local to each application instance.
- Kubernetes deployment has not been tested in a live cluster.
- Chaos Engineering has not been executed.
- Prometheus and Grafana require a running environment.
- OpenTelemetry traces are not stored persistently.
- Full 30-day SLO compliance has n, monitoring,
incident management, and continuous improvement.

The project provides a reproducible local environment
and documented operational practices suitable for
SRE Academy learning and demonstration.