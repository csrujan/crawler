# youtube.py
import requests
from config import YOUTUBE_API_KEY

class YouTubeExtractor:
    def extract(self, profile_url):
        # Extract channel ID from URL
        channel_id = self._get_channel_id(profile_url)
        if not channel_id:
            return {'error': 'Invalid YouTube URL'}
        api_url = f"https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&id={channel_id}&key={YOUTUBE_API_KEY}"
        resp = requests.get(api_url)
        if resp.status_code != 200:
            return {'error': 'API request failed'}
        data = resp.json()
        if not data['items']:
            return {'error': 'Channel not found'}
        item = data['items'][0]
        return {
            'title': item['snippet']['title'],
            'description': item['snippet']['description'],
            'email': None,  # Not available via API
            'category': item['snippet'].get('categoryId'),
            'subscribers': item['statistics'].get('subscriberCount'),
            'views': item['statistics'].get('viewCount'),
        }

    def _get_channel_id(self, url):
        # Simple extraction for /channel/ or /c/ URLs
        import re
        match = re.search(r"youtube.com/(?:channel|c)/([\w-]+)", url)
        return match.group(1) if match else None
