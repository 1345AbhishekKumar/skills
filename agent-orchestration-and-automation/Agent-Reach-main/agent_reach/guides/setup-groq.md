# Groq Whisper Configuration Guide

## Feature Description
When YouTube/Bilibili videos do not have subtitles, use Groq's Whisper API for speech-to-text transcription. Groq provides a free tier.

## Steps the Agent Can Perform Automatically

1. Check if configured:
```bash
agent-reach doctor | grep -i "groq\|whisper"
```

2. If user provides a key, write to configuration:
```python
from agent_reach.config import Config
c = Config()
c.set("groq_api_key", "USER_PROVIDED_KEY")
```

3. Test (optional):
```bash
curl -s https://api.groq.com/openai/v1/models \
  -H "Authorization: Bearer USER_PROVIDED_KEY" \
  -o /dev/null -w "%{http_code}"
```
Returns 200 = Available

## Steps Requiring User Action

Please tell the user:

> Video speech-to-text transcription requires a Groq API Key (free).
>
> Steps:
> 1. Open https://console.groq.com
> 2. Register with a Google account or email
> 3. Click "API Keys" on the left menu
> 4. Click "Create API Key"
> 5. Copy the generated Key and send it to me
>
> Groq provides a free tier, which is plenty for daily use.

## Action After Agent Receives Key

1. Write to config: `config.set("groq_api_key", key)`
2. Test API availability
3. Respond: "✅ Speech-to-text transcription enabled! Now when encountering videos without subtitles, I can extract the content for you."
