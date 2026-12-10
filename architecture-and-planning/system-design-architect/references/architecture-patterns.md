# Architecture Patterns Reference

## When to Use Each Style

### Monolith (Modular)
**Use when:** Small team (1–5 devs), early-stage product, unclear domain boundaries, simple CRUD app.
**Pros:** Simple to build, test, deploy. Low operational overhead.
**Cons:** Hard to scale individual components. Deployments risk whole system. Tech lock-in.
**Examples:** Internal tools, MVPs, simple SaaS.

### Microservices
**Use when:** Large team, distinct business domains, independent scaling requirements, mature product.
**Pros:** Independent deployments, tech diversity, fault isolation, team autonomy.
**Cons:** Network complexity, distributed tracing overhead, requires DevOps maturity.
**Examples:** E-commerce platforms, fintech, large SaaS.

### Serverless / FaaS
**Use when:** Unpredictable traffic, event-driven workflows, minimal ops team, cost-sensitive.
**Pros:** Zero infra management, pay-per-use, auto-scales to zero.
**Cons:** Cold starts, stateless constraint, vendor lock-in, hard to debug locally.
**Examples:** Webhooks, image processing pipelines, scheduled jobs, APIs with spiky traffic.

### Event-Driven
**Use when:** Loosely coupled services, audit trail needed, async workflows, high write throughput.
**Pros:** High decoupling, natural audit log, replay-ability, handles bursts well.
**Cons:** Eventual consistency complexity, harder debugging, message ordering challenges.
**Examples:** Order processing, real-time analytics, notification systems.

### Hybrid (most common)
**Use when:** Different parts of the system have different needs.
**Pattern:** Monolith core + serverless for async jobs + event streaming for analytics.

---

## Key Architecture Patterns

### API Gateway Pattern
- Single entry point for all clients
- Handles: routing, auth, rate limiting, SSL termination, request transformation
- Tools: AWS API Gateway, Kong, Nginx, Traefik

### BFF (Backend for Frontend)
- Separate API layer per client type (mobile BFF, web BFF)
- Prevents over-fetching; tailors responses per client
- Use when: mobile and web have very different data needs

### CQRS (Command Query Responsibility Segregation)
- Separate read and write models
- Write side → optimized for consistency
- Read side → optimized for query performance (denormalized, cached)
- Use when: read/write patterns differ significantly

### Event Sourcing
- Store state changes as immutable events, not current state
- Replay events to reconstruct state
- Natural audit log
- Use when: financial systems, compliance-heavy apps, complex domain logic

### Saga Pattern (Distributed Transactions)
- Sequence of local transactions coordinated by events or orchestration
- Choreography: services react to events
- Orchestration: central saga orchestrator directs steps
- Use when: cross-service transactions without 2PC

### Circuit Breaker
- Stops calling a failing service after threshold reached
- Three states: Closed (normal), Open (failing, fast-fail), Half-Open (testing recovery)
- Tools: Resilience4j, Hystrix (legacy), built into service meshes (Istio)

### Strangler Fig (Migration Pattern)
- Gradually replace a monolith by routing traffic to new services piece by piece
- Old system "strangles" as new system grows around it
- Zero-downtime migration strategy

---

## Load Balancing Algorithms

| Algorithm | Best For |
|---|---|
| Round Robin | Identical server specs, stateless requests |
| Least Connections | Variable session lengths |
| Least Response Time | Latency-sensitive APIs |
| IP Hash | Session persistence, stateful apps |
| Weighted | Mixed hardware capacity |
| Geo-Routing | Global apps, latency reduction |
| Consistent Hashing | Cache distribution, minimizing rehashing |

---

## Single Point of Failure (SPOF) Checklist
- Load balancers → run active-passive or active-active pairs
- Databases → primary + read replicas + failover
- Message brokers → clustered Kafka/RabbitMQ
- DNS → use multiple DNS providers or Route 53 with health checks
- API Gateways → horizontally scaled behind load balancer
