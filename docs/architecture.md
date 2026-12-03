# Nayma SRE Project - Architecture

**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy  
**Application:** Reliable Appointment Platform

## 1. Architecture Overview

The Nayma SRE Project is a cloud-native learning
environment designed to demonstrate Site Reliability
Engineering principles.

The project combines application development,
containerization, monitoring, observability,
automation, and incident management.

## 2. Architecture Diagram

```text
                  User
                   |
                   v
            Nayma Booking API
             Python + Flask
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
     SQLite     Prometheus  OpenTelemetry
    Database     Metrics       Traces
                   |             |
                   v             v
                Grafana      OTEL Collector
```

## 3. Application Layer

The application uses Python and Flask.

Main capabilities:

- Create appointments.
- Retrieve appointments.
- List appointments.
- Cancel appointments.
- Expose health checks.
- Expose Prometheus metrics.
- Generate OpenTelemetry traces.

The demonstration database is SQLite.

## 4. Containerization

Docker packages the application and its dependencies
into a reproducible container image.

Docker Compose orchestrates:

- Nayma Booking API.
- Prometheus.
- Grafana.
- OpenTelemetry Collector.

## 5. Monitoring

Prometheus collects HTTP metrics from the API.

Metrics include:

- HTTP request count.
- Request duration.
- Appointment creation count.
- Appointment cancellation count.

Grafana visualizes the metrics through six panels.

## 6. Distributed Tracing

OpenTelemetry instruments Flask HTTP requests.

Traces are sent to the OpenTelemetry Collector
through OTLP HTTP.

The Collector exports trace information to its logs
for demonstration purposes.

## 7. Kubernetes Architecture

The Kubernetes configuration includes:

- Namespace.
- ConfigMap.
- Deployment.
- Service.
- Horizontal Pod Autoscaler.
- Health and readiness probes.
- Resource requests and limits.

The Deployment specifies two replicas.

The HPA allows scaling between two and six replicas.

The Kubernetes configuration has been validated
with Kustomize but has not been deployed to a
live Kubernetes cluster.

## 8. Reliability Engineering

The project defines:

- Availability SLO.
- Appointment creation SLO.
- Latency objectives.
- Error budget policy.
- Prometheus alert rules.
- Synthetic monitoring.
- Incident response runbooks.
- Chaos Engineering experiment.

## 9. CI Pipeline

GitHub Actions performs:

1. Python compilation.
2. Ruff code quality checks.
3. Pytest execution.
4. Bandit security analysis.
5. Docker image build.
6. Kubernetes manifest validation.

## 10. Known Limitations

- SQLite is not configured for shared multi-pod storage.
- Kubernetes deployment is not validated in a live cluster.
- Chaos Engineering remains a planned experiment.
- Trace storage is not persistent.
- Production-grade authentication and authorization
  are outside the scope of this academic demonstration.

## 11. Conclusion

The architecture demonstrates how application
development and SRE practices can work together
to improve reliability, observability,
and operational readiness.