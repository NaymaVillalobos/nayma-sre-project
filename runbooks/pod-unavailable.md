# Pod Unavailable Runbook

**Project:** Nayma SRE Project  
**Service:** nayma-booking-api  
**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy

## 1. Purpose

This runbook provides instructions for investigating and
recovering unavailable Kubernetes pods supporting the
Nayma Booking API.

## 2. Incident Definition

**Incident:** PodUnavailable

**Severity:** Warning or Critical depending on service impact.

**Condition:** The number of available application replicas
falls below the desired replica count.

## 3. Customer Impact

Potential impacts include:

- Reduced application capacity.
- Increased request latency.
- Failed appointment requests.
- Reduced service redundancy.
- Complete service unavailability if all replicas fail.

## 4. Initial Assessment

1. Confirm the number of available replicas.
2. Identify unavailable pods.
3. Check the application Service.
4. Review recent deployments.
5. Determine whether customers are affected.

## 5. Kubernetes Investigation

Check pods:

```bash
kubectl get pods -n nayma-sre
```

Check deployment status:

```bash
kubectl get deployment nayma-booking-api -n nayma-sre
```

Describe affected pods:

```bash
kubectl describe pods -l app=nayma-booking-api -n nayma-sre
```

Check events:

```bash
kubectl get events -n nayma-sre --sort-by=.metadata.creationTimestamp
```

Check resource usage:

```bash
kubectl top pods -n nayma-sre
```

## 6. Common Failure Causes

Investigate:

- CrashLoopBackOff.
- ImagePullBackOff.
- OOMKilled.
- Failed readiness probes.
- Failed liveness probes.
- CPU or memory exhaustion.
- Insufficient cluster resources.
- Incorrect application configuration.

## 7. Log Investigation

Review application logs:

```bash
kubectl logs deployment/nayma-booking-api -n nayma-sre --tail=100
```

If a container restarted, review previous logs:

```bash
kubectl logs deployment/nayma-booking-api -n nayma-sre --previous
```

## 8. Mitigation

If the problem began after a deployment,
consider rollback after confirming the cause:

```bash
kubectl rollout undo deployment/nayma-booking-api -n nayma-sre
```

If the issue is related to resource exhaustion:

1. Review resource requests and limits.
2. Check actual resource consumption.
3. Verify HPA behavior.
4. Evaluate available cluster capacity.
5. Apply an appropriate configuration correction.

Avoid deleting pods repeatedly without investigating
the underlying failure.

## 9. Recovery Validation

Confirm:

- Desired replicas are available.
- All required pods are Ready.
- Application health checks succeed.
- Application readiness checks succeed.
- Synthetic monitoring passes.
- HTTP error rates remain acceptable.
- Application latency returns to expected levels.

Check rollout status:

```bash
kubectl rollout status deployment/nayma-booking-api -n nayma-sre
```

## 10. Incident Communication

Communicate:

- Incident severity.
- Number of affected replicas.
- Customer impact.
- Investigation findings.
- Mitigation actions.
- Recovery status.

## 11. Follow-up Actions

1. Document the incident timeline.
2. Identify the root cause.
3. Review resource configuration.
4. Improve health probes if necessary.
5. Review scaling policies.
6. Update operational documentation.

## 12. Lessons Learned

Record lessons learned after an actual incident
or controlled SRE Academy training exercise.