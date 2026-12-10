# Career & Recruiting

LinkedIn.

## LinkedIn

```bash
# Get personal profile
mcporter call 'linkedin-scraper.get_person_profile(linkedin_url: "https://linkedin.com/in/username")'

# Search people / candidates
mcporter call 'linkedin-scraper.search_people(keyword: "AI engineer", limit: 10)'

# Get company profile
mcporter call 'linkedin-scraper.get_company_profile(linkedin_url: "https://linkedin.com/company/xxx")'

# Search jobs
mcporter call 'linkedin-scraper.search_jobs(keyword: "software engineer", limit: 10)'
```

> **Login Required**: LinkedIn scraper requires a valid login session.

### Fallback Option

If MCP is unavailable, Jina Reader can be used:

```bash
curl -s "https://r.jina.ai/https://linkedin.com/in/username"
```
