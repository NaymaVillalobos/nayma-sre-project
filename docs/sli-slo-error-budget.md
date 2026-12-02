# Nayma SRE Project
## Service Level Indicators, Objectives and Error Budget

**Author:** Nayma Villalobos Porras
**Program:** SRE Academy
**Application:** Nayma Reliable Appointment Platform

---

## 1. Purpose

The purpose of this document is to define measurable
reliability objectives for the Nayma Booking API.

The strategy focuses on service availability,
appointment creation success, response latency,
and error budget management.

These objectives help balance service reliability
with continuous delivery.

---

## 2. Service Level Indicators (SLIs)

Service Level Indicators are measurable indicators
of service reliability and performance.

The Nayma Booking API uses the following SLIs:

| SLI | Description |
|-----|-------------|
| Availability | Percentage of HTTP requests without server errors |
| Appointment Success | Percentage of valid appointments created successfully |
| Read Latency | Response time for GET requests |
| Write Latency | Response time for POST requests |
| HTTP Error Rate | Percentage of requests returning HTTP 5xx |

---

## 3. Service Level Objectives (SLOs)

Service Level Objectives define the desired
reliability targets.

| SLI | SLO Target | Measurement Window |
|-----|------------|-------------------|
| Availability | 99.9% | Rolling 30 days |
| Appointment Creation | 99.5% | Rolling 30 days |
| GET Latency | 95% below 500 ms | Rolling 7 days |
| POST Latency | 95% below 800 ms | Rolling 7 days |
| HTTP 5xx Error Rate | Below 1% | Rolling 24 hours |

These are proposed academic reliability targets,
not measured production achievements.

---

## 4. Availability SLI

Availability is measured using HTTP request outcomes.

Successful requests are defined as requests
with HTTP status codes below 500.

Formula:

Availability =
Successful HTTP Requests / Total HTTP Requests × 100

PromQL: