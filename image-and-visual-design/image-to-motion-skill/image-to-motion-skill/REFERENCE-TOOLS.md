# REFERENCE-TOOLS.md — disclosed reference

Load when you need pricing, credits, and control comparison.

| Feature | Runway | Pika Labs | Kaiber | SVD |
|---|---|---|---|---|
| Primary Model | Gen-4.5, Veo 3.1, Seedance 2.0 | Pika 2.2+ | Audioreactive model | Open-source base |
| Entry Price | $12-15/mo Standard 625 credits | $8-10/mo Standard 700 credits | $5/mo Explorer 300 credits | Free local |
| Pro Price | $80/mo 8000 credits | $35/mo ($28 annual) commercial rights | $15/mo Pro 1000 credits | API varies |
| Cost per 5s | ~$1.15 Standard, ~20 credits | ~$0.24 Pro, 20 credits per 5s | Varies, 4K upscaling expensive | GPU cost only |
| Max Native | 720p base, 1080p/ProRes +5cr/s | 1080p | 4K with extra credit burn | 576x1024 |
| Watermark-free | Paid yes | Pro yes | Paid yes | Self-hosted yes |
| Commercial | Pro+ included | Pro required | Paid included | License dependent |
| Generation Speed | 2-5 min | 30-90 sec | 1-3 min | Depends on GPU |
| Strength | Cinematic fidelity, Director Mode, Motion Brush, best temporal consistency | Speed, UGC aesthetic, Pikaframes (up to 25s, 5 keyframes), Pikaffects, character consistency | 50 free credits, audioreactivity, style transfer, Flipbook | Free, customizable via ComfyUI/Forge, motion_bucket_id 50-150 |
| Weakness | 720p base costs extra for HD, learning curve | Motion jitter vs Runway, single camera move at a time | Unpredictable credit burn on upscale, less precise camera | Steep learning curve, 2-5s clips, reflections static issue |
| Best For | Professional/cinematic hero clips | Viral TikTok/Reels, rapid testing | Music videos, artistic/minimalist | Dev/research, custom pipelines |

Pricing model: credit-based. Experimentation costs money except SVD local.

Billing transparency: WaveSpeedAI Pika API $0.04/s 720p, $0.06/s 1080p.

Recommendation rule:
- Need depth + weight + camera choreography -> Runway
- Need volume + hook + speed -> Pika
- Need beat sync + painterly -> Kaiber
- Need control + free + you have GPU -> SVD

Multi-tool workflow (high impact):
1. Runway 3-5s hero hook (cinematic)
2. Pika B-roll fast cuts / transformations
3. CapCut / Runway editor for beat-sync, text, safe zone check
