import requests
from bs4 import BeautifulSoup
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

def extract_video_id(url):
    parsed = urlparse(url)
    if parsed.hostname in ["www.youtube.com", "youtube.com"]:
        return parse_qs(parsed.query)["v"][0]
    elif parsed.hostname == "youtu.be":
        return parsed.path[1:]
    return None

def get_youtube_metadata(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        
        author = soup.find("link", itemprop="name")
        author_name = author['content'] if author else "YouTube Creator"
        
        date_meta = soup.find("meta", itemprop="uploadDate")
        upload_date = date_meta['content'] if date_meta else "2026-05-04"
        
        # Fallback: Agar transcript nahi hai toh description nikal lo
        desc_meta = soup.find("meta", property="og:description")
        description = desc_meta['content'] if desc_meta else ""
        
        return author_name, upload_date, description
    except:
        return "YouTube Creator", "2026-05-04", ""

def scrape_youtube(url):
    try:
        video_id = extract_video_id(url)
        author, pub_date, description = get_youtube_metadata(url)

        try:
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
            full_text = " ".join([t['text'] for t in transcript_list])
        except:
            # ✅ Fix: Transcript nahi mili toh description use karo
            full_text = description if description else "Transcript not available"

        return {
            "source_url": url,
            "source_type": "youtube",
            "author": author,
            "published_date": pub_date,
            "content": full_text
        }
    except Exception as e:
        return {"source_url": url, "source_type": "youtube", "author": "Error", "content": "Error"}