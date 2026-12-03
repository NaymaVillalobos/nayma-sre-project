# Nayma SRE Project - Demo Guide

**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy  
**Duration:** 10-15 minutes

## 1. Introduction (1 minute)

Introduce the project:

Nayma SRE Project is a reliable appointment booking
platform designed to demonstrate Site Reliability
Engineering principles.

Explain the main objectives:

- Reliability
- Observability
- Automation
- Incident Management
- Resilience

## 2. Architecture Overview (2 minutes)

Explain the architecture:

```text
User
 |
 v
Nayma Booking API
 |
 +---- SQLite
 |
 +---- Prometheus ----> Grafana
 |
 +---- OpenTelemetry ----> Collector
```

Mention that Docker Compose runs the local environment.

Kubernetes manifests demonstrate orchestration
configuration but have not been deployed to a live cluster.

## 3. Application Demonstration (2 minutes)

Show the health endpoint:

```bash
curl http://localhost:8080/health
```

Show readiness:

```bash
curl http://localhost:8080/ready
```

Show appointments:

```bash
curl http://localhost:8080/appointments
```

Explain that the application supports creating,
retrieving, and cancelling appointments.

## 4. Monitoring Demonstration (2 minutes)

Open Prometheus:

http://localhost:9090

Run:

```promql
up{job="nayma-booking-api"}
```

Explain:

- 1 means Prometheus can scrape the application.
- 0 means Prometheus cannot scrape the application.

Open Grafana:

http://localhost:3000

Show the Nayma SRE Service Health Dashboard.

Explain:

- Service Status
- Requests per Second
- HTTP Error Rate
- API Latency p95
- Appointments Created
- Service Availability

## 5. OpenTelemetry Demonstration (2 minutes)

Generate a request:

```bash
curl http://localhost:8080/appointments
```

Inspect Collector logs:

```bash
docker compose logs --tail=100 otel-collector
```

Explain:

- Trace ID
- Span ID
- Request duration
- Service name

## 6. Synthetic Monitoring (2 minutes)

Run:

```bash
python synthetic/health-check.py
```

Then:

```bash
python synthetic/booking-journey.py
```

Explain the booking journey:

1. Create appointment.
2. Retrieve appointment.
3. Cancel appointment.
4. Verify cancellation.

## 7. SLI, SLO and Error Budget (1 minute)

Explain the proposed objectives:

- Availability: 99.9%.
- Appointment creation success: 99.5%.
- GET latency: 95% below 500 ms.
- POST latency: 95% below 800 ms.

Explain that 99.9% availability over 30 days
corresponds to a theoretical 43.2-minute
downtime equivalent.

These are academic targets, not verified
production SLO achievements.

## 8. Incident Management (1 minute)

Show the four runbooks:

- High Error Rate.
- High Latency.
- Application Down.
- Pod Unavailable.

Explain the simulated postmortem.

Mention that the postmortem is a training scenario.

## 9. CI Pipeline (1 minute)

Open GitHub Actions.

Show:

- Python Tests and Quality: PASS.
- Docker Build: PASS.
- Kubernetes Validation: PASS.

Explain that automated checks help detect
problems before deployment.

## 10. Chaos Engineering (1 minute)

Explain the planned pod failure experiment.

The experiment has not been executed because
no Kubernetes test cluster was configured.

Do not present expected recovery results
as actual measurements.

## 11. Conclusion (1 minute)

Summarize:

The Nayma SRE Project demonstrates how monitoring,
automation, observability, and operational processes
can improve service reliability.

Highlight the importance of measuring reliability
and continuously improving systems.