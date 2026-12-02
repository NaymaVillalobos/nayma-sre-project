# Pod Failure Chaos Experiment

**Project:** Nayma SRE Project  
**Author:** Nayma Villalobos Porras  
**Program:** SRE Academy  
**Environment:** Kubernetes Test Environment  
**Status:** Planned - Not Yet Executed

## 1. Objective

Evaluate the ability of Kubernetes to recover
from the unexpected failure of an application pod.

## 2. Hypothesis

If one application pod is removed, Kubernetes
should create a replacement pod and restore
the desired replica count.

## 3. Preconditions

- Kubernetes test cluster is available.
- Nayma Booking API is deployed.
- Two application pods are Ready.
- Monitoring is operational.
- Synthetic health checks are available.
- The experiment is authorized.
- No active incidents exist.

## 4. Experiment

1. Confirm that two application pods are Ready.
2. Start continuous synthetic monitoring.
3. Delete one application pod.
4. Observe Kubernetes recovery.
5. Record application availability.
6. Measure recovery time.
7. Confirm that two pods are Ready again.

## 5. Success Criteria

- Kubernetes creates a replacement pod.
- The Deployment returns to two Ready replicas.
- No sustained increase in HTTP 5xx errors.
- Synthetic monitoring continues successfully.
- Target recovery time is below 60 seconds.

## 6. Abort Conditions

Stop the experiment if:

- Both application pods become unavailable.
- HTTP error rate exceeds 5%.
- Service availability is lost continuously.
- Recovery exceeds five minutes.
- Unexpected infrastructure failures occur.

## 7. Expected Observations

Kubernetes should detect the missing pod
and create a replacement to restore the
desired replica count.

Actual behavior must be measured during execution.

## 8. Actual Results

**Execution date:** Not executed  
**Environment:** Pending  
**Recovery time:** Not measured  
**HTTP errors observed:** Not measured  
**Synthetic monitoring result:** Pending  
**Final pod status:** Pending  

## 9. Lessons Learned

Complete this section after executing
the controlled experiment.