# LATEST AI RADAR

> Automated tracking of AI tools, news, and pricing from [Matt Wolfe's YouTube channel](https://www.youtube.com/@mreflow) (@mreflow)

This repo auto-monitors Matt Wolfe's channel for new videos, extracts AI tools mentioned with usage descriptions and pricing, and sends Gmail notifications when new content drops.

## How It Works

1. **GitHub Actions** runs every 6 hours checking for new videos
2. **Python script** fetches video data via YouTube Data API v3
3. **Extracts** tools, usage, and pricing from video descriptions
4. **Commits** new video summaries to this repo automatically
5. **Sends Gmail** notification with tool summary

## Video Index (Jan 2026 - Present)

<!-- VIDEO_INDEX_START -->
| # | Date | Video | Tools | Views |
|---|---|---|---|---|
| 1 | 2026-02-27 | [AI News: AI's Biggest Stand Just Happened](videos/01-ai-news-ais-biggest-stand-just-happened.md) | 14 | 58K |
| 2 | 2026-02-26 | [Google Upgraded Nano Banana (Free and Super Fast)!](videos/02-google-upgraded-nano-banana.md) | 2 | 67K |
| 3 | 2026-02-25 | [Anthropic Is Mad That China Did What They Did](videos/03-anthropic-is-mad-that-china-did-what-they-did.md) | 3 | 37K |
| 4 | 2026-02-20 | [AI News: 5 New Models Dropped This Week!](videos/04-ai-news-5-new-models-dropped-this-week.md) | 18 | 77K |
| 5 | 2026-02-19 | [The AI Tools You'll ACTUALLY Use Every Day](videos/05-the-ai-tools-youll-actually-use-every-day.md) | 10 | 57K |
| 6 | 2026-02-18 | [Anthropic Just Defied the US Military](videos/06-anthropic-just-defied-the-us-military.md) | 2 | 68K |
| 7 | 2026-02-17 | [The Clawdbot Story Just Took a WILD Turn](videos/07-the-clawdbot-story-just-took-a-wild-turn.md) | 2 | 133K |
| 8 | 2026-02-15 | [AI News: This Video Model Has Everyone Freaked Out!](videos/08-ai-news-this-video-model-has-everyone-freaked-out.md) | 4 | 109K |
| 9 | 2026-02-14 | [This Was ChatGPT's Last Resort (And They Did It)](videos/09-this-was-chatgpts-last-resort.md) | 3 | 52K |
| 10 | 2026-02-13 | [The AI Wake-Up Call Everyone Needs Right Now!](videos/10-the-ai-wake-up-call-everyone-needs.md) | 5 | 178K |
| 11 | 2026-02-08 | [AI News: The AI Launch That Crashed The Market](videos/11-ai-news-the-ai-launch-that-crashed-the-market.md) | 2 | 100K |
| 12 | 2026-02-07 | [New Claude & GPT Models Just Dropped (It's War!)](videos/12-new-claude-gpt-models-just-dropped.md) | 4 | 71K |
| 13 | 2026-02-06 | [Autonomous AI Agents Have Gone Too Far!](videos/13-autonomous-ai-agents-have-gone-too-far.md) | 4 | 87K |
| 14 | 2026-01-30 | [AI News: Google's Infinite AI Worlds](videos/14-ai-news-googles-infinite-ai-worlds.md) | 3 | 76K |
| 15 | 2026-01-28 | [You're Being Misled About What AI Can Actually Do](videos/15-youre-being-misled-about-what-ai-can-do.md) | 3 | 26K |
| 16 | 2026-01-27 | [Why People Are Freaking Out About Clawdbot](videos/16-why-people-are-freaking-out-about-clawdbot.md) | 3 | 302K |
| 17 | 2026-01-25 | [AI News: Is OpenAI Speed Running Their Downfall?](videos/17-ai-news-is-openai-speed-running-their-downfall.md) | 3 | 68K |
| 18 | 2026-01-22 | [AI News: Claude Can Now Control Your Computer!](videos/18-ai-news-claude-can-now-control-your-computer.md) | 3 | 84K |
| 19 | 2026-01-18 | [CES 2026 Proved We've Run Out of Problems to Solve](videos/19-ces-2026-proved-weve-run-out-of-problems.md) | 2 | 27K |
| 20 | 2026-01-15 | [The Only CES Tech Worth Talking About](videos/20-the-only-ces-tech-worth-talking-about.md) | 3 | 58K |
| 21 | 2026-01-12 | [The Biggest AI News Updates Were NOT at CES](videos/21-the-biggest-ai-news-updates-were-not-at-ces.md) | 2 | 76K |
| 22 | 2026-01-08 | [The Nvidia Groq Acquisition Explained](videos/22-the-nvidia-groq-acquisition-explained.md) | 4 | 59K |
| 23 | 2026-01-05 | [AI News: 28 Headlines No One Expected](videos/23-ai-news-28-headlines-no-one-expected.md) | 3 | 88K |
| 24 | 2026-01-03 | [Did ChatGPT Just Kill Nano Banana?](videos/24-did-chatgpt-just-kill-nano-banana.md) | 4 | 327K |
| 25 | 2026-01-01 | [AI NEWS: GPT-5.2 Is HERE!](videos/25-ai-news-gpt-52-is-here.md) | 4 | 52K |
| 26 | 2026-01-01 | [Did We Just Get the Nano Banana of Video?](videos/26-did-we-just-get-the-nano-banana-of-video.md) | 5 | 69K |
| 27 | 2026-01-01 | [OpenAI's Code Red Explained](videos/27-openais-code-red-explained.md) | 3 | 98K |
<!-- VIDEO_INDEX_END -->

## Master Tools Table

Here's a consolidated view of the most frequently mentioned AI tools across all videos:

| Tool | Category | Price | Videos Mentioned |
|---|---|---|---|
| **ChatGPT (OpenAI)** | AI Assistant | Free / $20/mo Plus | 10+ |
| **Claude (Anthropic)** | AI Assistant | Free / $20/mo Pro | 12+ |
| **Gemini (Google)** | AI Assistant | Free / $20/mo Advanced | 8+ |
| **Nano Banana / Nano Banana 2** | Image Generation | Free | 5+ |
| **Cursor** | AI Code Editor | Free / $20/mo Pro | 4+ |
| **Perplexity** | AI Search | Free / $20/mo Pro | 3+ |
| **Runway** | Video Generation | $12/mo Standard | 3+ |
| **Pika Labs** | Video Generation | Free tier + paid | 3+ |
| **Claude Computer Use** | AI Agent | Claude Pro $20/mo | 3+ |
| **NotebookLM (Google)** | AI Research/Notes | Free | 3+ |
| **Grok (xAI)** | AI Assistant | X Premium+ | 2+ |
| **ElevenLabs** | Voice AI | Free / $5/mo+ | 2+ |
| **Leonardo.AI** | Image Generation | Free / $12/mo | 2+ |
| **Manus AI** | AI Agents | N/A | 2+ |
| **Seedance (ByteDance)** | Video Generation | N/A | 2+ |
| **Groq** | AI Inference | API pricing | 1 |
| **Tavus Phoenix-4** | Video Avatars | N/A | 1 |
| **Optimizely Opal** | Marketing AI | Enterprise | 2 |
| **WhisperFlow (Wispr)** | Voice-to-Text | N/A | 1 |
| **Feedly** | AI News Aggregator | Free / $6/mo Pro | 1 |
| **Granola** | AI Meeting Notes | N/A | 1 |
| **Comet Browser** | AI Browser | Free | 1 |
| **QuiverAI Arrow 1.0** | AI Platform | N/A | 1 |
| **Qwen 3.5** | Open LLM | Free/Open-source | 1 |

## Setup (For Automation)

### 1. Clone and install
```bash
git clone https://github.com/mlnjsh/LATEST-AI-RADAR.git
cd LATEST-AI-RADAR
pip install -r requirements.txt
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env with your API keys
```

### 3. Required API Keys

| Service | Purpose | Get it at |
|---|---|---|
| YouTube Data API v3 | Fetch video data | [Google Cloud Console](https://console.cloud.google.com/) |
| Gmail App Password | Email notifications | [Google App Passwords](https://myaccount.google.com/apppasswords) |

### 4. GitHub Secrets (for Actions)
Add these secrets to your repo settings:
- `YOUTUBE_API_KEY`
- `YOUTUBE_CHANNEL_ID` (default: `UCi1TLbplEHIBMWKj10lkdAw`)
- `GMAIL_ADDRESS` (your Gmail address)
- `GMAIL_APP_PASSWORD` (16-char app password)
- `NOTIFY_EMAIL` (where to receive alerts)

### 5. Backfill existing videos
```bash
python scripts/monitor.py backfill 2026-01-01
```

### 6. Check for new videos manually
```bash
python scripts/monitor.py
```

## Email Alert Format

When a new video is detected, you'll receive a styled HTML email with:
- Video title and thumbnail
- Direct YouTube link
- AI tools table with descriptions and pricing
- Link to full analysis on GitHub

## License

MIT - Use freely.

---

*Built with Python, YouTube Data API, Gmail SMTP, and GitHub Actions*
*Auto-updated every 6 hours*
