# Application Down Runbook

**Project:** Nayma SRE Project  
**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy

## 1. Purpose

This runbook explains how to investigate and recover
the Nayma Booking API when the application becomes unavailable.

## 2. Alert Definition

**Alert:** ApplicationDown

**Severity:** Critical

**Condition:** Prometheus cannot scrape the application
for three consecutive minutes.

## 3. Initial Investigation

Check application health:

- Verify the health endpoint.
- Review application logs.
- Check Docker containers.
- Review Kubernetes pod status.
- Check recent deployments.

## 4. Health Verification

Check application health:

```bash
curl -i http://localhost:8080/health
```

Check application readiness:

```bash
curl -i http://localhost:8080/ready
```

Expected result:

HTTP 200 OK.

## 5. Docker Investigation

Check running containers:

```bash
docker compose ps
```

Review application logs:

```bash
docker compose logs --tail=100 nayma-booking-api
```

Review Prometheus logs:

```bash
docker compose logs --tail=100 prometheus
```

## 6. Kubernetes Investigation

Check application pods:

```bash
kubectl get pods -n nayma-sre
```

Check deployment status:

```bash
kubectl get deployment nayma-booking-api -n nayma-sre
```

Inspect application pods:

```bash
kubectl describe pods -l app=nayma-booking-api -n nayma-sre
```

Review Kubernetes events:

```bash
kubectl get events -n nayma-sre --sort-by=.metadata.creationTimestamp
```

## 7. Prometheus Investigation

Check application target availability:

```promql
up{job="nayma-booking-api"}
```

Interpretation:

- 1: Prometheus can collect application metrics.
- 0: Prometheus cannot collect application metrics.

A successful scrape does not guarantee that all booking
operations are functioning correctly.

## 8. Incident Mitigation

If the incident was caused by a recent Kubernetes deployment,
consider rolling back after confirming the cause:

```bash
kubectl rollout undo deployment/nayma-booking-api -n nayma-sre
```

If the application container is stopped in the Docker
laboratory environment, investigate the cause and restart:

```bash
docker compose up -d nayma-booking-api
```

Avoid repeated restarts without investigating the root cause.

## 9. Recovery Validation

Confirm the following:

- Health endpoint returns HTTP 200.
- Readiness endpoint returns HTTP 200.
- Prometheus reports up = 1.
- Synthetic health check passes.
- Synthetic booking journey passes.
- HTTP error rate returns to acceptable levels.
- Required containers or Kubernetes pods are healthy.

## 10. Incident Communication

Communicate:

- Incident start time.
- Incident severity.
- Customer impact.
- Affected services.
- Investigation findings.
- Mitigation actions.
- Recovery confirmation.

## 11. Follow-up Actions

After service recovery:

1. Document the incident timeline.
2. Identify the root cause.
3. Review alert effectiveness.
4. Create corrective actions.
5. Update operational documentation.

## 12. Lessons Learned

Record lessons learned after an actual incident
or controlled SRE Academy training exercise.