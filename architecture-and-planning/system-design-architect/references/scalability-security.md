# Scalability, Security & DevOps Reference

## Scalability Patterns

### Vertical vs. Horizontal Scaling
| | Vertical (Scale Up) | Horizontal (Scale Out) |
|---|---|---|
| Method | Add CPU/RAM to server | Add more servers |
| Complexity | Simple | Requires load balancer, shared state |
| Limits | Hardware ceiling | Virtually unlimited |
| Fault tolerance | Single point of failure | Redundant |
| Cost | Expensive per unit | Cheaper at scale |

**Rule of thumb:** Start vertical; switch to horizontal when you hit ~70% resource utilization or need redundancy.

### Auto-Scaling
- **Cloud auto-scaling groups** (AWS ASG, GCP MIGs): scale based on CPU, memory, or custom metrics
- Scale-out trigger: CPU > 70% for 2 minutes → add instance
- Scale-in: CPU < 30% for 10 minutes → remove instance
- Use **predictive scaling** for known traffic patterns (e.g., scale up before market open)

### Circuit Breaker Pattern
```
States:
- CLOSED (normal): requests flow through
- OPEN (failure): fast-fail all requests, return fallback
- HALF-OPEN (recovery): allow one test request

Thresholds (example):
- Open after: 5 failures in 10 seconds
- Half-open after: 30 second timeout
- Close after: 2 successful test requests

Tools: Resilience4j (Java), opossum (Node.js), Polly (.NET)
```

### Database Scaling
**Read bottlenecks:**
- Read replicas (PostgreSQL streaming replication)
- Read from replica, write to primary
- Cache frequently read, rarely changed data in Redis

**Write bottlenecks:**
- Connection pooling: PgBouncer (PostgreSQL), HikariCP (Java)
- Sharding (horizontal partitioning)
- CQRS: separate read/write models
- Queue writes (async, eventual consistency acceptable)

**Connection Pooling Config (PgBouncer example):**
```ini
[databases]
mydb = host=primary port=5432 dbname=mydb

[pgbouncer]
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 25
```

### Message Queues & Async Processing

**When to go async:**
- Operation takes > 200ms
- User doesn't need immediate result (email, report generation)
- Smoothing traffic spikes (order processing)
- Decoupling services

**Tools:**
| Tool | Best For |
|---|---|
| Redis Streams / BullMQ | Simple job queues, Node.js apps |
| RabbitMQ | Reliable message routing, complex topologies |
| Apache Kafka | High-throughput event streaming, event sourcing |
| AWS SQS | Managed, serverless-friendly queues |
| AWS SNS + SQS | Fan-out to multiple consumers |

**Idempotency Pattern (critical for queues):**
```
1. Generate idempotency key before enqueuing (UUID)
2. Worker checks: has this key been processed? (Redis/DB lookup)
3. If yes → skip (already done)
4. If no → process → mark key as done → cleanup key after TTL
```

---

## Security

### OWASP Top 10 (2023) — Mitigations

1. **Broken Access Control** → Enforce authorization on every endpoint, server-side
2. **Cryptographic Failures** → AES-256 at rest, TLS 1.3 in transit, bcrypt for passwords
3. **Injection** → Parameterized queries, ORMs, input validation
4. **Insecure Design** → Threat model early, defense in depth
5. **Security Misconfiguration** → IaC with security defaults, disable unused features
6. **Vulnerable Components** → Automated dependency scanning (Dependabot, Snyk)
7. **Auth Failures** → MFA, account lockout, secure password reset
8. **Software Integrity Failures** → Signed artifacts, SBOM, CI/CD pipeline integrity
9. **Logging Failures** → Structured audit logs, anomaly alerting
10. **SSRF** → Allowlist outbound requests, block internal IP ranges

### Encryption
**At Rest:**
- Database: Transparent Data Encryption (TDE) or filesystem encryption (LUKS)
- Files: S3 SSE-KMS (server-side encryption with KMS-managed keys)
- Passwords: bcrypt (cost factor 12+), Argon2id

**In Transit:**
- TLS 1.3 everywhere
- HSTS (HTTP Strict Transport Security) header
- Certificate pinning for mobile apps

### Secrets Management
- **Never** hardcode secrets or commit to git
- Development: `.env` files (gitignored)
- Production: AWS Secrets Manager, HashiCorp Vault, GCP Secret Manager
- Rotation: automate secret rotation; app fetches fresh secret on startup or via SDK
- Scan git history: `git-secrets`, `truffleHog`, GitHub secret scanning

### Audit Logging
Every mutation (create/update/delete) should log:
```json
{
  "timestamp": "2024-01-15T10:30:00Z",
  "userId": "user_123",
  "action": "UPDATE_PROFILE",
  "resourceType": "User",
  "resourceId": "user_456",
  "changes": { "email": { "from": "old@x.com", "to": "new@x.com" } },
  "ipAddress": "203.0.113.1",
  "userAgent": "Mozilla/5.0..."
}
```
Store audit logs separately (immutable, long retention). Never delete audit logs.

---

## Resilience & Fault Tolerance

### Redundancy Targets by Tier
| Component | Strategy |
|---|---|
| Load Balancer | Active-passive pair; health-check monitored |
| API Servers | Minimum 3 instances across 2+ AZs |
| Database | Primary + 1 read replica + automated failover |
| Cache | Redis Sentinel (HA) or Redis Cluster |
| Message Broker | Kafka cluster (3 brokers min) |

### Disaster Recovery Terms
- **RTO (Recovery Time Objective):** Max acceptable downtime. How fast must you recover?
- **RPO (Recovery Point Objective):** Max acceptable data loss. How much data can you lose?

| Tier | RTO | RPO | Strategy |
|---|---|---|---|
| Critical (payments) | < 1 min | ~ 0 | Active-active multi-region |
| Important (core app) | < 15 min | < 1 min | Active-passive with hot standby |
| Standard | < 1 hr | < 15 min | Warm standby |
| Non-critical | < 4 hr | < 1 hr | Cold standby / restore from backup |

### Graceful Degradation
- If recommendation service fails → show generic/cached recommendations
- If payment service is slow → queue payment, confirm async
- If search service fails → fall back to basic DB query
- If image service fails → show placeholder

### Health Checks
```yaml
# Kubernetes liveness + readiness probes
livenessProbe:
  httpGet:
    path: /health/live
    port: 3000
  initialDelaySeconds: 10
  periodSeconds: 10

readinessProbe:
  httpGet:
    path: /health/ready  # checks DB, cache connections
    port: 3000
  initialDelaySeconds: 5
  periodSeconds: 5
```

---

## Deployment & DevOps

### CI/CD Pipeline Stages
```
1. Code Push → PR Review
2. CI Triggers:
   a. Lint + Format check
   b. Unit tests
   c. Integration tests
   d. Security scan (SAST, dependency audit)
   e. Build Docker image
   f. Push to container registry
3. Deploy to Staging:
   a. Run E2E tests
   b. Performance tests (k6, Locust)
4. Manual approval gate (for production)
5. Deploy to Production:
   a. Canary release (5% traffic) or blue-green
   b. Monitor error rate + latency (15 min)
   c. Full rollout or auto-rollback

Tools: GitHub Actions, GitLab CI, CircleCI, ArgoCD (GitOps)
```

### Containerization
```dockerfile
# Multi-stage build (Node.js example)
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/node_modules ./node_modules
COPY . .
EXPOSE 3000
USER node
CMD ["node", "src/index.js"]
```

### Kubernetes Key Resources
```yaml
# Horizontal Pod Autoscaler
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
spec:
  minReplicas: 3
  maxReplicas: 20
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

### Monitoring Stack
| Layer | Tool | Purpose |
|---|---|---|
| Metrics | Prometheus + Grafana | CPU, memory, request rate, error rate, latency |
| Logs | ELK (Elasticsearch + Logstash + Kibana) or Loki + Grafana | Structured log aggregation |
| Traces | Jaeger or OpenTelemetry + Tempo | Distributed tracing across services |
| Alerts | Alertmanager / PagerDuty | On-call alerting |
| APM | Datadog / New Relic (managed alternative) | All-in-one |

### Key Metrics (SLIs)
- **Availability:** Uptime % (target 99.9% = 8.7 hrs downtime/year)
- **Latency:** p50, p95, p99 response times
- **Error Rate:** 5xx errors / total requests
- **Throughput:** Requests per second

### Feature Flags & Canary Releases
```
Feature Flags (LaunchDarkly, Unleash, Flagsmith):
- Enable features for % of users without deploying
- Instant rollback without code change
- A/B testing built-in

Canary Release:
1. Deploy new version to 5% of servers
2. Monitor error rate + latency for 15–30 min
3. Gradually increase: 5% → 25% → 50% → 100%
4. Auto-rollback if error rate exceeds threshold

Blue-Green Deployment:
1. Run two identical environments (blue = live, green = new)
2. Switch load balancer to green
3. Keep blue on standby for instant rollback
```

---

## Rough Cloud Cost Reference (AWS, 2024)

| Service | Rough Monthly Cost |
|---|---|
| EC2 t3.medium (2vCPU, 4GB) | ~$30/mo |
| EC2 m5.xlarge (4vCPU, 16GB) | ~$140/mo |
| RDS PostgreSQL db.t3.medium (Multi-AZ) | ~$100/mo |
| RDS PostgreSQL db.r6g.large (Multi-AZ) | ~$350/mo |
| ElastiCache Redis t3.medium | ~$50/mo |
| S3 (100GB + requests) | ~$5–10/mo |
| CloudFront (1TB transfer) | ~$85/mo |
| ALB (Application Load Balancer) | ~$20/mo + usage |
| EKS cluster (control plane) | ~$73/mo |
| SQS (1M messages) | ~$0.40 |
| MSK (Kafka managed, 3 brokers) | ~$500/mo |
| API Gateway (1M calls) | ~$3.50 |
| Lambda (1M invocations, 128MB) | ~$0.20 |
