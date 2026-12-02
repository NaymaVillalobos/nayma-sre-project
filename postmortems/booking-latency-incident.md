# Booking API High Latency Incident

**Project:** Nayma SRE Project  
**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy  
**Incident Type:** Training Scenario  
**Severity:** SEV-2  
**Status:** Resolved (Simulated)

## 1. Executive Summary

This document describes a simulated high-latency incident
affecting the Nayma Booking API.

Following an application deployment, API response latency
increased significantly.

The incident was detected through Prometheus monitoring
and investigated using Grafana and OpenTelemetry.

The simulated incident lasted 18 minutes.

## 2. Customer Impact

During the incident:

- Appointment creation became slower.
- Customers experienced increased response times.
- API availability was maintained.
- No confirmed data loss occurred.

The incident violated the defined latency SLO.

## 3. Incident Timeline

| Time | Event |
|---|---|
| 10:00 | New application version deployed |
| 10:03 | API latency increased |
| 10:05 | Prometheus alert triggered |
| 10:07 | Incident investigation started |
| 10:10 | OpenTelemetry traces reviewed |
| 10:12 | Database query identified as bottleneck |
| 10:14 | Rollback initiated |
| 10:18 | API latency returned to normal |

All times are illustrative and represent a training exercise.

## 4. Detection

The simulated incident was detected through:

- Prometheus HighLatency alert.
- Grafana API Latency p95 panel.
- OpenTelemetry traces.
- Application performance metrics.

Observed latency scenario:

Before deployment:

420 milliseconds.

After deployment:

2.8 seconds.

## 5. Root Cause

A new application version introduced an inefficient
database query.

The query performed an unnecessary full-table scan,
increasing response times.

The missing database index contributed to the problem.

## 6. Contributing Factors

- Insufficient database performance testing.
- Missing query performance thresholds.
- Lack of deployment performance validation.
- Inadequate database indexing.

## 7. Mitigation

The response team performed a simulated rollback
to the previous stable application version.

Example Kubernetes command:

```bash
kubectl rollout undo deployment/nayma-booking-api -n nayma-sre
```

This command is documented for training purposes
and was not executed as part of this simulated incident.

## 8. Recovery Validation

The simulated recovery criteria included:

- API p95 latency below 800 milliseconds.
- HTTP error rate below 1%.
- Application health checks successful.
- Kubernetes pods Ready.
- Synthetic monitoring successful.

## 9. Corrective Actions

| Action | Priority | Responsible Role |
|---|---|---|
| Add database index | High | Application Developer |
| Add performance regression tests | High | QA Engineer |
| Improve query monitoring | Medium | SRE Engineer |
| Add deployment latency checks | High | DevOps Engineer |
| Review database access patterns | Medium | Application Developer |

## 10. What Went Well

- Monitoring identified increased latency.
- Dashboards provided visibility.
- Tracing supported investigation.
- Rollback procedures were documented.

## 11. What Could Be Improved

- Earlier detection of inefficient queries.
- Better performance testing.
- Automated deployment validation.
- More detailed database monitoring.

## 12. Lessons Learned

This simulated incident demonstrates the importance
of proactive monitoring, observability,
performance testing, and safe deployment strategies.

The objective is continuous system improvement,
not assigning blame.

## 13. Conclusion

The Nayma SRE Project demonstrates how Site Reliability
Engineering practices can support incident detection,
investigation, mitigation, recovery, and continuous
reliability improvement.