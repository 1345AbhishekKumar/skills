# Data Storage Reference

## Database Selection Framework

### SQL (Relational)
**Tools:** PostgreSQL 16, MySQL 8, SQLite (local/embedded)
**Use when:**
- Data is structured with clear relationships
- ACID transactions are required (finance, payments, inventory)
- Complex JOINs across entities
- Strong consistency is non-negotiable

**ACID Properties:**
- **Atomic:** Entire transaction succeeds or fully rolls back
- **Consistent:** DB moves from one valid state to another
- **Isolated:** Concurrent transactions don't interfere
- **Durable:** Committed data survives crashes

**PostgreSQL-specific advantages:** JSONB columns (hybrid SQL/NoSQL), full-text search, PostGIS for geo, excellent partitioning.

---

### Document Store (NoSQL)
**Tools:** MongoDB 7, Firestore, DynamoDB (document mode)
**Use when:**
- Data is semi-structured / JSON-heavy
- Schema evolves frequently
- Hierarchical data that maps naturally to documents
- No complex cross-collection JOINs needed

**Avoid when:** Multiple entities need to be queried together relationally.

---

### Wide-Column Store
**Tools:** Apache Cassandra 4, ScyllaDB, AWS Keyspaces
**Use when:**
- Massive write throughput (millions of writes/sec)
- Time-series data (metrics, logs, IoT)
- Geographically distributed with multi-region writes
- Known access patterns (Cassandra is query-driven, design tables around queries)

**Key rule:** Design the schema around how data will be queried, not how it's related.

---

### Key-Value Store
**Tools:** Redis 7.2, Memcached, DynamoDB (KV mode)
**Use when:**
- Caching (sessions, API responses, computed values)
- Rate limiting counters
- Pub/Sub messaging
- Leaderboards (sorted sets)
- Feature flags

**Redis data structures:** Strings, Lists, Sets, Sorted Sets, Hashes, HyperLogLog, Streams.

---

### Graph Database
**Tools:** Neo4j, Amazon Neptune, ArangoDB
**Use when:**
- Data is relationship-heavy (social graphs, recommendation engines)
- Traversal queries are frequent (friends-of-friends, shortest path)
- Knowledge graphs

---

### Time-Series Database
**Tools:** InfluxDB, TimescaleDB (PostgreSQL extension), Prometheus
**Use when:**
- Metrics, monitoring, IoT sensor data
- Data has a timestamp as primary key
- Aggregate queries over time windows

---

### Blob / Object Storage
**Tools:** AWS S3, Google Cloud Storage, Azure Blob, Cloudflare R2
**Use when:**
- Storing files, images, videos, documents
- CDN origin for media delivery
- Data lake / archive

---

## Multi-Database Strategies (Polyglot Persistence)
Use different databases for different services based on their needs:
- User profiles → PostgreSQL (relational, ACID)
- Product catalog → MongoDB (flexible schema)
- Sessions/cache → Redis
- Activity feeds → Cassandra (time-ordered writes)
- Recommendations → Neo4j
- Media files → S3

---

## Sharding & Partitioning

### Horizontal Sharding Strategies
**Range-based:** Shard by value range (e.g., user_id 1–1M on shard 1).
- Simple but can create hot spots.

**Hash-based:** Hash the shard key, modulo number of shards.
- Even distribution, but hard to add shards later.

**Consistent Hashing:** Map keys and nodes onto a hash ring.
- Minimal reshuffling when nodes added/removed.
- Used by Cassandra, DynamoDB.

**Directory-based:** Lookup service maps keys to shards.
- Most flexible, but lookup service becomes a bottleneck.

### PostgreSQL Partitioning (without external sharding)
- Range partitioning by date → time-series data
- List partitioning by region → multi-tenant data
- Hash partitioning → even distribution

---

## Caching Strategy

### What to Cache
| Data Type | Cache? | TTL |
|---|---|---|
| User sessions | Yes | 15–60 min |
| API responses (read-heavy, slow queries) | Yes | 1–5 min |
| Static config / feature flags | Yes | 5–60 min |
| User-specific personalized data | Carefully | Short TTL |
| Financial balances | No | — |
| Real-time inventory | No | — |

### Cache Invalidation Patterns
- **TTL (Time-to-Live):** Cache expires after fixed duration. Simple, may serve stale data.
- **Write-through:** Write to cache + DB simultaneously. Always fresh, write latency added.
- **Write-behind (write-back):** Write to cache first, async to DB. Fast writes, risk of data loss.
- **Cache-aside (lazy loading):** Read from DB on cache miss, populate cache. Most common.
- **Event-driven invalidation:** Service publishes event on data change; cache listener invalidates.

### Redis Caching Patterns
```
# Cache-aside pattern
result = redis.get(key)
if result is None:
    result = db.query(...)
    redis.setex(key, ttl=300, value=result)
return result
```

### CDN Caching
- Cache static assets (JS, CSS, images, fonts) at edge nodes
- Cache public API responses at CDN edge (with Cache-Control headers)
- Use cache-busting via content hashing in filenames (e.g., `main.a3f8c1.js`)
- Tools: Cloudflare, AWS CloudFront, Fastly
