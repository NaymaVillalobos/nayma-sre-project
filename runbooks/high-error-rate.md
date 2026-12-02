# High Error Rate Runbook

**Project:** Nayma SRE Project  
**Service:** nayma-booking-api  
**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy

## 1. Purpose

This runbook provides operational guidance for investigating
and mitigating elevated HTTP 5xx error rates in the Nayma Booking API.

## 2. Alert Definition

**Alert:** HighErrorRate

**Severity:** Critical

**Condition:** More than 5% HTTP 5xx responses for 5 minutes.

## 3. Customer Impact

Customers may experience:

- Failed appointment creation.
- Failed appointment retrieval.
- Failed appointment cancellation.
- Delayed or unavailable API responses.

## 4. Initial Assessment

1. Confirm the alert in Prometheus.
2. Review the Grafana HTTP Error Rate dashboard.
3. Determine which endpoints are affected.
4. Check whether the issue began after a deployment.
5. Assess customer impact.

## 5. Investigation

Check Kubernetes pod status:

```bash
kubectl get pods -n nayma-sre
```

Check application logs:

```bash
kubectl logs deployment/nayma-booking-api -n nayma-sre --tail=100
```

Check recent Kubernetes events:

```bash
kubectl get events -n nayma-sre --sort-by=.metadata.creationTimestamp
```

Review deployment status:

```bash
kubectl rollout status deployment/nayma-booking-api -n nayma-sre
```

## 6. Prometheus Investigation

HTTP 5xx error rate:

```promql
100 *
sum(rate(http_requests_total{job="nayma-booking-api",status=~"5.."}[5m]))
/
sum(rate(http_requests_total{job="nayma-booking-api"}[5m]))
```

Requests by endpoint:

```promql
sum by (endpoint) (
  rate(http_requests_total{job="nayma-booking-api"}[5m])
)
```

## 7. Mitigation

If a recent deployment caused the incident:

```bash
kubectl rollout undo deployment/nayma-booking-api -n nayma-sre
```

Only perform rollback after confirming that it is appropriate.

If the incident is related to resource exhaustion:

1. Review CPU and memory usage.
2. Check pod restarts.
3. Review scaling behavior.
4. Apply the appropriate resource or capacity correction.

## 8. Recovery Validation

Confirm:

- Application health endpoint returns HTTP 200.
- Readiness checks succeed.
- HTTP 5xx error rate returns below the alert threshold.
- Synthetic monitoring passes.
- Kubernetes pods are Ready.
- No new critical alerts are firing.

## 9. Communication

Notify the responsible incident team.

Include:

- Incident severity.
- Customer impact.
- Affected service.
- Investigation status.
- Mitigation actions.
- Recovery confirmation.

## 10. Follow-up Actions

After recovery:

1. Document the incident timeline.
2. Identify contributing factors.
3. Perform a blameless postmortem when appropriate.
4. Create corrective actions.
5. Update monitoring and runbooks.

## 11. Lessons Learned

Record findings and improvements after an actual incident
or controlled training exercise.
