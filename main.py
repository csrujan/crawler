# main.py
from platforms.youtube import YouTubeExtractor
from platforms.instagram import InstagramExtractor
from platforms.facebook import FacebookExtractor
from platforms.twitter import TwitterExtractor
from platforms.linkedin import LinkedInExtractor
from platforms.tiktok import TikTokExtractor

PLATFORMS = {
    'youtube': YouTubeExtractor,
    'instagram': InstagramExtractor,
    'facebook': FacebookExtractor,
    'twitter': TwitterExtractor,
    'linkedin': LinkedInExtractor,
    'tiktok': TikTokExtractor,
}

def extract_info(platform, profile_url):
    extractor_class = PLATFORMS.get(platform.lower())
    if not extractor_class:
        print(f"Platform {platform} not supported.")
        return
    extractor = extractor_class()
    data = extractor.extract(profile_url)
    print(f"Extracted data for {platform}:")
    print(data)

if __name__ == "__main__":
    # Example usage
    # Replace with actual profile URLs
    extract_info('youtube', 'https://www.youtube.com/c/CHANNEL_NAME')
    extract_info('instagram', 'https://www.instagram.com/USERNAME/')
    extract_info('facebook', 'https://www.facebook.com/USERNAME')
    extract_info('twitter', 'https://twitter.com/USERNAME')
    extract_info('linkedin', 'https://www.linkedin.com/in/USERNAME/')
    extract_info('tiktok', 'https://www.tiktok.com/@USERNAME')
