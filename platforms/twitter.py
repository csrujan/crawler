# twitter.py
import requests
from config import TWITTER_BEARER_TOKEN

class TwitterExtractor:
    def extract(self, profile_url):
        username = self._get_username(profile_url)
        if not username:
            return {'error': 'Invalid Twitter URL'}
        headers = {'Authorization': f'Bearer {TWITTER_BEARER_TOKEN}'}
        api_url = f"https://api.twitter.com/2/users/by/username/{username}?user.fields=public_metrics,description,verified"
        resp = requests.get(api_url, headers=headers)
        if resp.status_code != 200:
            return {'error': 'API request failed'}
        data = resp.json()
        user = data.get('data', {})
        return {
            'username': user.get('username'),
            'description': user.get('description'),
            'followers': user.get('public_metrics', {}).get('followers_count'),
            'verified': user.get('verified'),
        }

    def _get_username(self, url):
        import re
        match = re.search(r"twitter.com/([A-Za-z0-9_]+)", url)
        return match.group(1) if match else None
