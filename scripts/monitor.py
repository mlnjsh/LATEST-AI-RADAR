#!/usr/bin/env python3
"""
LATEST AI RADAR - YouTube Channel Monitor & WhatsApp Notifier
Monitors Matt Wolfe's (@mreflow) YouTube channel for new videos,
extracts AI tools/pricing info, updates GitHub repo, and sends WhatsApp alerts.
"""

import os
import re
import json
import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv
from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi
from twilio.rest import Client

load_dotenv()

# ── Config ──────────────────────────────────────────────────────────────────
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = os.getenv("YOUTUBE_CHANNEL_ID", "UCi1TLbplEHIBMWKj10lkdAw")
TWILIO_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
WHATSAPP_TO = os.getenv("TWILIO_WHATSAPP_TO", "whatsapp:+919890444163")
REPO_ROOT = Path(__file__).resolve().parent.parent
VIDEOS_DIR = REPO_ROOT / "videos"
STATE_FILE = REPO_ROOT / "scripts" / ".last_check.json"


def get_youtube_service():
    return build("youtube", "v3", developerKey=YOUTUBE_API_KEY)


def fetch_latest_videos(youtube, max_results=10):
    """Fetch latest videos from the channel."""
    request = youtube.search().list(
        part="snippet",
        channelId=CHANNEL_ID,
        maxResults=max_results,
        order="date",
        type="video",
    )
    response = request.execute()
    videos = []
    for item in response.get("items", []):
        vid = {
            "video_id": item["id"]["videoId"],
            "title": item["snippet"]["title"],
            "description": item["snippet"]["description"],
            "published_at": item["snippet"]["publishedAt"],
            "thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
            "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}",
        }
        videos.append(vid)
    return videos


def get_video_details(youtube, video_id):
    """Get full video details including complete description."""
    request = youtube.videos().list(part="snippet,contentDetails", id=video_id)
    response = request.execute()
    if response["items"]:
        item = response["items"][0]
        return {
            "title": item["snippet"]["title"],
            "description": item["snippet"]["description"],
            "published_at": item["snippet"]["publishedAt"],
            "duration": item["contentDetails"]["duration"],
            "tags": item["snippet"].get("tags", []),
        }
    return None


def extract_tools_from_description(description):
    """Parse the video description to extract AI tools, links, and pricing."""
    tools = []
    lines = description.split("\n")
    in_resources = False

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Detect "Resources From Today's Video" section
        if "resources from today" in line.lower() or "tools mentioned" in line.lower():
            in_resources = True
            continue

        # Stop at next section
        if in_resources and (
            line.startswith("Let's work together")
            or line.startswith("#")
            or line.startswith("Time Stamps")
            or line.startswith("Socials:")
        ):
            in_resources = False
            continue

        if in_resources and ":" in line:
            parts = line.split(":", 1)
            tool_name = parts[0].strip()
            link = parts[1].strip() if len(parts) > 1 else ""
            if tool_name and len(tool_name) < 80:
                tools.append({"name": tool_name, "link": link, "price": "N/A"})

    # Also extract timestamps as topic indicators
    timestamps = []
    for line in lines:
        ts_match = re.match(r"(\d+:\d+)\s+(.+)", line.strip())
        if ts_match:
            timestamps.append({"time": ts_match.group(1), "topic": ts_match.group(2)})

    return tools, timestamps


def get_transcript_summary(video_id):
    """Try to get the video transcript for summarization."""
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        full_text = " ".join([entry["text"] for entry in transcript])
        # Return first 2000 chars as a summary basis
        return full_text[:2000]
    except Exception:
        return None


def generate_video_markdown(video_data, tools, timestamps, transcript_snippet=None):
    """Generate a markdown file for a single video."""
    date_str = video_data["published_at"][:10]
    title = video_data["title"]
    url = f"https://www.youtube.com/watch?v={video_data.get('video_id', '')}"

    md = f"""# {title}

**Date:** {date_str}
**Channel:** Matt Wolfe (@mreflow)
**URL:** {url}
**Duration:** {video_data.get('duration', 'N/A')}

## Summary

{video_data.get('description', '')[:500]}...

## AI Tools & Products Mentioned

| # | Tool/Product | Description/Usage | Price |
|---|---|---|---|
"""
    for i, tool in enumerate(tools, 1):
        name = tool["name"].replace("|", "\\|")
        link = tool.get("link", "").replace("|", "\\|")
        price = tool.get("price", "N/A")
        md += f"| {i} | **{name}** | {link} | {price} |\n"

    if not tools:
        md += "| - | No specific tools listed | See description for details | - |\n"

    if timestamps:
        md += "\n## Timestamps\n\n"
        for ts in timestamps:
            md += f"- **{ts['time']}** - {ts['topic']}\n"

    md += f"\n---\n*Auto-generated by LATEST AI RADAR on {datetime.date.today()}*\n"
    return md


def generate_whatsapp_message(video_data, tools):
    """Create a concise WhatsApp message for a new video alert."""
    title = video_data["title"]
    url = f"https://www.youtube.com/watch?v={video_data.get('video_id', '')}"
    date_str = video_data["published_at"][:10]

    msg = f"""🚨 *NEW AI VIDEO ALERT* 🚨

📺 *{title}*
📅 Date: {date_str}
🔗 {url}

"""
    if tools:
        msg += "🛠️ *Tools Mentioned:*\n"
        for tool in tools[:10]:  # Limit to 10 for WhatsApp readability
            msg += f"• {tool['name']}"
            if tool.get("price") and tool["price"] != "N/A":
                msg += f" ({tool['price']})"
            msg += "\n"

    msg += "\n📊 Full analysis: github.com/YOUR_USERNAME/LATEST-AI-RADAR"
    return msg


def send_whatsapp(message):
    """Send WhatsApp message via Twilio."""
    if not TWILIO_SID or not TWILIO_TOKEN:
        print("[WARN] Twilio credentials not set. Skipping WhatsApp.")
        return False
    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        msg = client.messages.create(
            body=message,
            from_=WHATSAPP_FROM,
            to=WHATSAPP_TO,
        )
        print(f"[OK] WhatsApp sent: {msg.sid}")
        return True
    except Exception as e:
        print(f"[ERR] WhatsApp failed: {e}")
        return False


def load_state():
    """Load last check state."""
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"last_video_id": None, "last_check": None, "processed_ids": []}


def save_state(state):
    """Save check state."""
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2, default=str)


def sanitize_filename(title):
    """Convert title to a safe filename."""
    safe = re.sub(r'[^\w\s-]', '', title.lower())
    safe = re.sub(r'[-\s]+', '-', safe).strip('-')
    return safe[:80]


def process_video(youtube, video_id, send_alert=True):
    """Process a single video: extract data, create markdown, optionally alert."""
    print(f"[INFO] Processing video: {video_id}")

    details = get_video_details(youtube, video_id)
    if not details:
        print(f"[WARN] Could not fetch details for {video_id}")
        return None

    details["video_id"] = video_id
    tools, timestamps = extract_tools_from_description(details["description"])
    transcript = get_transcript_summary(video_id)

    # Generate and save markdown
    md_content = generate_video_markdown(details, tools, timestamps, transcript)
    filename = sanitize_filename(details["title"]) + ".md"
    filepath = VIDEOS_DIR / filename
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[OK] Saved: {filepath}")

    # Send WhatsApp alert
    if send_alert:
        whatsapp_msg = generate_whatsapp_message(details, tools)
        send_whatsapp(whatsapp_msg)

    return {"title": details["title"], "file": filename, "tools_count": len(tools)}


def update_readme(processed_videos):
    """Update the main README.md with the video index."""
    readme_path = REPO_ROOT / "README.md"
    if readme_path.exists():
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = ""

    # Find and replace the video index section
    index_start = "<!-- VIDEO_INDEX_START -->"
    index_end = "<!-- VIDEO_INDEX_END -->"

    index_md = f"{index_start}\n"
    index_md += "| # | Date | Video | Tools Count |\n"
    index_md += "|---|---|---|---|\n"
    for i, v in enumerate(processed_videos, 1):
        index_md += f"| {i} | {v.get('date', 'N/A')} | [{v['title']}](videos/{v['file']}) | {v['tools_count']} |\n"
    index_md += f"{index_end}\n"

    if index_start in content:
        pattern = re.escape(index_start) + r".*?" + re.escape(index_end)
        content = re.sub(pattern, index_md.strip(), content, flags=re.DOTALL)
    else:
        content += "\n" + index_md

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("[OK] README.md updated")


def check_for_new_videos():
    """Main function: check for new videos and process them."""
    print(f"\n{'='*60}")
    print(f"LATEST AI RADAR - Check at {datetime.datetime.now()}")
    print(f"{'='*60}")

    youtube = get_youtube_service()
    state = load_state()
    processed_ids = set(state.get("processed_ids", []))

    videos = fetch_latest_videos(youtube, max_results=5)
    new_videos = [v for v in videos if v["video_id"] not in processed_ids]

    if not new_videos:
        print("[INFO] No new videos found.")
        state["last_check"] = str(datetime.datetime.now())
        save_state(state)
        return

    print(f"[INFO] Found {len(new_videos)} new video(s)!")

    results = []
    for video in new_videos:
        result = process_video(youtube, video["video_id"], send_alert=True)
        if result:
            result["date"] = video["published_at"][:10]
            results.append(result)
            processed_ids.add(video["video_id"])

    # Update state
    state["processed_ids"] = list(processed_ids)
    state["last_check"] = str(datetime.datetime.now())
    if videos:
        state["last_video_id"] = videos[0]["video_id"]
    save_state(state)

    print(f"\n[DONE] Processed {len(results)} video(s)")


def backfill_videos(since_date="2026-01-01"):
    """Backfill all videos since a given date."""
    print(f"\n{'='*60}")
    print(f"LATEST AI RADAR - Backfill since {since_date}")
    print(f"{'='*60}")

    youtube = get_youtube_service()
    state = load_state()
    processed_ids = set(state.get("processed_ids", []))

    # Fetch videos published after since_date
    request = youtube.search().list(
        part="snippet",
        channelId=CHANNEL_ID,
        maxResults=50,
        order="date",
        type="video",
        publishedAfter=f"{since_date}T00:00:00Z",
    )
    response = request.execute()

    all_videos = []
    for item in response.get("items", []):
        vid = {
            "video_id": item["id"]["videoId"],
            "title": item["snippet"]["title"],
            "published_at": item["snippet"]["publishedAt"],
        }
        all_videos.append(vid)

    # Handle pagination
    while "nextPageToken" in response:
        request = youtube.search().list(
            part="snippet",
            channelId=CHANNEL_ID,
            maxResults=50,
            order="date",
            type="video",
            publishedAfter=f"{since_date}T00:00:00Z",
            pageToken=response["nextPageToken"],
        )
        response = request.execute()
        for item in response.get("items", []):
            vid = {
                "video_id": item["id"]["videoId"],
                "title": item["snippet"]["title"],
                "published_at": item["snippet"]["publishedAt"],
            }
            all_videos.append(vid)

    print(f"[INFO] Found {len(all_videos)} videos since {since_date}")

    results = []
    for video in all_videos:
        if video["video_id"] in processed_ids:
            print(f"[SKIP] Already processed: {video['title']}")
            continue
        result = process_video(youtube, video["video_id"], send_alert=False)
        if result:
            result["date"] = video["published_at"][:10]
            results.append(result)
            processed_ids.add(video["video_id"])

    # Update state
    state["processed_ids"] = list(processed_ids)
    state["last_check"] = str(datetime.datetime.now())
    save_state(state)

    # Update README
    update_readme(results)
    print(f"\n[DONE] Backfilled {len(results)} video(s)")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "backfill":
        since = sys.argv[2] if len(sys.argv) > 2 else "2026-01-01"
        backfill_videos(since)
    else:
        check_for_new_videos()
