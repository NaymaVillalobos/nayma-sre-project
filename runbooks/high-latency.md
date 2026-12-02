# High Latency Runbook

**Project:** Nayma SRE Project  
**Service:** nayma-booking-api  
**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy

## 1. Purpose

This runbook describes how to investigate and mitigate
high response times affecting the Nayma Booking API.

## 2. Alert Definition

**Alert:** HighLatency

**Severity:** Warning

**Condition:** API p95 latency exceeds 800 milliseconds
for 10 consecutive minutes.

## 3. Customer Impact

Customers may experience:

- Slow appointment creation.
- Delayed appointment retrieval.
- Slow cancellation responses.
- Increased application response times.

## 4. Initial Assessment

1. Confirm the alert in Prometheus.
2. Review the Grafana API Latency p95 panel.
3. Identify affected endpoints.
4. Check whether latency increased after a deployment.
5. Determine customer impact.

## 5. Investigation

Check Kubernetes pods:

```bash
kubectl get pods -n nayma-sre
```

Check resource usage:

```bash
kubectl top pods -n nayma-sre
```

Review application logs:

```bash
kubectl logs deployment/nayma-booking-api -n nayma-sre --tail=100
```

Check deployment history:

```bash
kubectl rollout history deployment/nayma-booking-api -n nayma-sre
```

## 6. Prometheus Investigation

API p95 latency:

```promql
histogram_quantile(
  0.95,
  sum by (le) (
    rate(http_request_duration_seconds_bucket{
      job="nayma-booking-api"
    }[5m])
  )
)
```

Request rate:

```promql
sum(rate(http_requests_total{
  job="nayma-booking-api"
}[5m]))
```

## 7. OpenTelemetry Investigation

Review traces to identify:

- Slow HTTP requests.
- Expensive database operations.
- Increased processing time.
- Unexpected application delays.

Compare trace durations before and after recent changes.

## 8. Mitigation

If latency increased after a deployment,
consider rollback after confirming the cause:

```bash
kubectl rollout undo deployment/nayma-booking-api -n nayma-sre
```

If the issue is related to resource saturation:

1. Review CPU and memory usage.
2. Check pod resource limits.
3. Verify HPA behavior.
4. Consider capacity adjustments.

## 9. Recovery Validation

Confirm:

- API p95 latency returns below 800 milliseconds.
- Health and readiness checks succeed.
- Synthetic monitoring passes.
- Error rate remains within acceptable limits.
- Kubernetes pods are Ready.

## 10. Communication

Provide updates containing:

- Incident severity.
- Affected endpoints.
- Customer impact.
- Investigation findings.
- Mitigation actions.
- Recovery confirmation.

## 11. Follow-up Actions

After recovery:

1. Document the incident timeline.
2. Identify root causes.
3. Review performance regressions.
4. Improve tests and monitoring.
5. Update the runbook.

## 12. Lessons Learned

Record findings and corrective actions
after an actual incident or training exercise.