# Application Troubleshooting

Synthetic training material. Revision 2.0.

## AP-01 Internal error

APP-500 indicates an internal application failure. Inspect application logs using the correlation ID.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-02 Unavailable service

APP-503 indicates service unavailability. Check the service health dashboard.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-03 Dependency timeout

APP-504 indicates an upstream timeout. Check dependent service availability.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-04 Escalation threshold

An application issue persisting for more than 30 minutes must be escalated to application support.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-05 Correlation identifiers

Use the same correlation ID across application and dependency logs when tracing a request.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-06 Latency investigation

Compare request duration with dependency duration and queue waiting time.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-07 Deployment checks

Compare the first observed failure with recent deployment timestamps. A matching timestamp alone does not prove causality.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-08 Cache failures

APP-507 indicates a cache capacity failure in this fictional application. Check cache memory usage and eviction counts.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-09 Queue delays

APP-508 indicates a delayed background job. Inspect queue age and worker health.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-10 Recovery verification

Confirm recovery using a successful representative request and recent error-rate observations.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.

## AP-11 Incident handover

Record affected operations, correlation IDs, timestamps and unresolved dependencies.

Record the affected operation and relevant evidence in the support case. Do not include credentials or assume that an unverified action succeeded.
