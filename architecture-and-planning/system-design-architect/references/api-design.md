# API Design & Authentication Reference

## API Style Selection

| Style | Best For | Avoid When |
|---|---|---|
| REST | Public APIs, CRUD, web/mobile | Complex relational data needs, many round trips |
| GraphQL | Complex UIs, mobile (bandwidth sensitive), multiple clients | Simple CRUD, teams unfamiliar with it |
| gRPC | Internal microservices, high-throughput, streaming | Public APIs, browser clients (limited support) |
| WebSockets | Real-time bidirectional (chat, live feeds, gaming) | Simple request/response |

---

## REST API Design Principles

### URL Structure
- Resources as **plural nouns**: `/users`, `/products`, `/orders`
- Hierarchical for owned resources: `/users/{id}/orders/{orderId}`
- Never verbs: ❌ `/getUser`, ❌ `/createProduct`
- Lowercase, hyphen-separated: `/product-categories`

### HTTP Methods
| Method | Action | Idempotent | Safe |
|---|---|---|---|
| GET | Read | Yes | Yes |
| POST | Create | No | No |
| PUT | Replace entire resource | Yes | No |
| PATCH | Partial update | No | No |
| DELETE | Remove | Yes | No |

### Status Codes
- `200 OK` — successful GET/PATCH/DELETE
- `201 Created` — successful POST (include Location header)
- `204 No Content` — success with no response body
- `400 Bad Request` — validation failure, malformed request
- `401 Unauthorized` — not authenticated
- `403 Forbidden` — authenticated but not authorized
- `404 Not Found` — resource doesn't exist
- `409 Conflict` — duplicate, version conflict
- `422 Unprocessable Entity` — semantic validation error
- `429 Too Many Requests` — rate limited
- `500 Internal Server Error` — unexpected server failure

### Query Parameters
```
# Filtering
GET /products?category=electronics&inStock=true&minPrice=10&maxPrice=500

# Sorting
GET /products?sort=price_asc
GET /products?sort=-createdAt  (minus = descending)

# Pagination (cursor-based preferred over offset for large datasets)
GET /products?cursor=eyJpZCI6MTIzfQ&limit=20

# Offset-based (simpler, but inconsistent under mutations)
GET /products?page=2&limit=10
```

### Versioning Strategies
- **URL path** (most common): `/api/v1/users` → `/api/v2/users`
- **Header**: `Accept: application/vnd.myapp.v2+json`
- **Query param**: `/users?version=2` (least recommended)

### Response Envelope Pattern
```json
{
  "data": { ... },
  "meta": {
    "page": 1,
    "totalCount": 250,
    "hasMore": true
  },
  "errors": []
}
```

---

## GraphQL Design

### Schema-First Design
Define types before implementation:
```graphql
type User {
  id: ID!
  email: String!
  posts: [Post!]!
  followers: [User!]!
}

type Post {
  id: ID!
  title: String!
  content: String!
  author: User!
  createdAt: DateTime!
}

type Query {
  user(id: ID!): User
  posts(limit: Int, cursor: String): PostConnection!
}

type Mutation {
  createPost(input: CreatePostInput!): Post!
  updatePost(id: ID!, input: UpdatePostInput!): Post!
}
```

### GraphQL Best Practices
- Implement **DataLoader** to batch and cache DB calls (prevents N+1 queries)
- Set **query depth limits** (max depth 5–7) to prevent malicious deeply nested queries
- Set **query complexity limits** to prevent expensive queries
- Use **persisted queries** in production for security and performance
- Error handling: always returns `200 OK`; errors in `errors[]` array alongside partial data

---

## Authentication

### JWT (JSON Web Tokens) — Recommended for stateless APIs
```
Header.Payload.Signature
eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjMiLCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3MDAwMDB9.abc123
```

**Access Token:** Short-lived (15 min – 1 hr). Sent via `Authorization: Bearer <token>`.
**Refresh Token:** Long-lived (7–30 days). Stored in HTTP-only cookie. Used to get new access tokens.

```
Token Refresh Flow:
1. Access token expires → 401 response
2. Client sends refresh token (HTTP-only cookie) to /auth/refresh
3. Server validates refresh token, issues new access token
4. Client retries original request
```

**JWT Pitfalls:**
- Don't store sensitive data in payload (base64 decoded, not encrypted)
- Always verify signature server-side
- Use short expiry + refresh token rotation
- Maintain a token blocklist (Redis) for logout/revocation

### Session-Based Auth (Stateful)
- Server stores session in Redis with session ID
- Client holds session ID in HTTP-only cookie
- Lookup on every request: `Redis.get(sessionId)`
- **Pros:** Easy revocation, less data in cookie
- **Cons:** Redis becomes bottleneck, horizontal scaling needs shared session store

### API Keys
- Static tokens for server-to-server or developer access
- Store hashed in DB (never plaintext)
- Scope keys to specific permissions
- Support rotation / expiry
- **Cons:** No built-in expiry, if leaked grants full access

### OAuth 2.0 + OpenID Connect
- **OAuth 2.0:** Authorization framework — grants a 3rd party app access to user's resources
- **OpenID Connect:** Identity layer on top of OAuth 2.0 — proves who the user is (returns ID Token)
- Use for: "Sign in with Google/GitHub", SSO, third-party integrations

### SSO (Single Sign-On)
- User logs in once to Identity Provider (IdP)
- IdP issues token; apps trust it without re-authentication
- Protocols: SAML 2.0 (enterprise), OpenID Connect (modern web)
- Tools: Auth0, Okta, Keycloak, AWS Cognito

---

## Authorization Models

### RBAC (Role-Based Access Control)
```
User → Role → Permissions
Admin → [read, write, delete, manage_users]
Editor → [read, write]
Viewer → [read]
```
Simple, widely understood. Best for most apps.

### ABAC (Attribute-Based Access Control)
```
Policy: Allow IF user.department == "HR" 
        AND resource.classification == "internal"
        AND time BETWEEN 09:00 AND 17:00
```
Highly granular. Use for complex enterprise access rules.

### ACL (Access Control List)
```
resource: document_456
  - user_123: read, write
  - user_789: read
  - group_hr: read
```
Per-resource permissions. Great for Google Docs-style sharing. Hard to audit at scale.

---

## Rate Limiting

### Strategies
- **Fixed Window:** Count requests per time window (e.g., 100 req/min). Simple but burst-prone at window edge.
- **Sliding Window:** Rolling time window. Smoother, more accurate.
- **Token Bucket:** Tokens refill at fixed rate; each request consumes a token. Allows controlled bursts.
- **Leaky Bucket:** Requests processed at fixed rate; overflow dropped. Smooth output.

### Implementation
```
Headers to return:
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 47
X-RateLimit-Reset: 1700000060
Retry-After: 30  (on 429 response)
```

Rate limit by: IP address, API key, user ID, or combination.
Store counters in Redis with TTL matching the window.

---

## API Security Checklist
- [ ] HTTPS everywhere (TLS 1.2+, prefer 1.3)
- [ ] Input validation on all endpoints (whitelist, not blacklist)
- [ ] Parameterized queries / ORM (prevent SQL injection)
- [ ] CORS configured to trusted domains only
- [ ] Rate limiting on all public endpoints
- [ ] WAF (AWS WAF, Cloudflare) for known attack pattern filtering
- [ ] CSRF tokens for cookie-based auth in browsers
- [ ] XSS prevention: sanitize inputs, HTTP-only cookies, Content-Security-Policy header
- [ ] No sensitive data in URLs (use request body/headers)
- [ ] API versioning to allow breaking change management
- [ ] Audit log all mutations
