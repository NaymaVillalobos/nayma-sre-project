# Nayma SRE Project - Presentation Script

**Presenter:** Nayma Villalobos Porras  
**Program:** SRE Academy  
**Project:** Reliable Appointment Platform  
**Estimated duration:** 10-15 minutes

## 1. Introduction

Hello, my name is Nayma Villalobos Porras.

Today I will present my SRE Academy project,
Nayma SRE Project: Reliable Appointment Platform.

The objective of this project is to demonstrate
how Site Reliability Engineering practices
can improve application reliability,
observability, automation, and incident response.

I developed an appointment booking API and
implemented monitoring and operational practices
around it.

## 2. Application Overview

The application is developed using Python and Flask.

It allows users to create, retrieve, list,
and cancel appointments.

SQLite is used as the demonstration database.

The application exposes health and readiness endpoints,
as well as Prometheus metrics.

## 3. Architecture

The local environment runs through Docker Compose.

It includes four main services:

1. Nayma Booking API.
2. Prometheus.
3. Grafana.
4. OpenTelemetry Collector.

Prometheus collects application metrics.

Grafana visualizes service health and performance.

OpenTelemetry provides traces that help
understand how HTTP requests are processed.

## 4. Reliability Objectives

The project defines several proposed SLOs.

The availability objective is 99.9%
over a rolling 30-day period.

Appointment creation success has a target of 99.5%.

The latency objectives are:

- 95% of GET requests below 500 milliseconds.
- 95% of POST requests below 800 milliseconds.

For a 99.9% availability target,
the theoretical downtime equivalent
over 30 days is approximately 43.2 minutes.

These are academic targets and not
verified production SLO achievements.

## 5. Monitoring and Observability

I implemented Prometheus to collect metrics
such as request count, error rate,
and response latency.

Grafana displays six monitoring panels:

- Service Status.
- Requests per Second.
- HTTP Error Rate.
- API Latency p95.
- Appointments Created.
- Service Availability.

I also implemented OpenTelemetry tracing.

The Collector receives trace data from
the application and exports it to logs
for demonstration purposes.

## 6. Synthetic Monitoring

I created two synthetic monitoring scripts.

The first validates the health endpoint.

The second simulates a complete booking journey:

1. Create an appointment.
2. Retrieve the appointment.
3. Cancel the appointment.
4. Verify cancellation.

These tests help identify functional failures
that may not be detected by basic health checks.

## 7. Incident Management

The project includes four operational runbooks:

- High Error Rate.
- High Latency.
- Application Down.
- Pod Unavailable.

I also documented a simulated high-latency incident
using a blameless postmortem approach.

The objective is to learn from incidents
and improve system reliability.

## 8. Kubernetes and Resilience

I created Kubernetes manifests for the application.

The configuration includes:

- Two replicas.
- Rolling updates.
- Health and readiness probes.
- Resource requests and limits.
- Horizontal Pod Autoscaling.

The manifests were validated using Kustomize.

However, I did not deploy them to a live cluster.

I also documented a pod failure Chaos Engineering
experiment, which remains planned and not executed.

## 9. CI Pipeline

I implemented a GitHub Actions workflow.

The workflow automatically performs:

- Python compilation.
- Ruff code quality checks.
- Pytest execution.
- Bandit security analysis.
- Docker image build.
- Kubernetes manifest validation.

The initial pipeline execution completed successfully,
with all three jobs passing.

## 10. Lessons Learned

This project helped me understand
how different SRE practices work together.

I learned that service reliability
requires more than application availability.

It also requires monitoring,
automation, incident response,
and measurable reliability objectives.

The project reinforced the importance
of testing and validating each component
before moving to the next stage.

## 11. Conclusion

In conclusion, Nayma SRE Project demonstrates
how Site Reliability Engineering principles
can be applied to a practical application.

The project combines application development,
monitoring, tracing, automation,
and operational documentation.

Thank you for your time.