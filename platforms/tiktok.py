# tiktok.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from config import TIKTOK_COOKIE

class TikTokExtractor:
    def extract(self, profile_url):
        options = webdriver.ChromeOptions()
        options.add_argument(f'cookie={TIKTOK_COOKIE}')
        driver = webdriver.Chrome(options=options)
        driver.get(profile_url)
        time.sleep(5)
        try:
            followers = driver.find_element(By.XPATH, "//strong[contains(@title,'Followers')]").text
        except Exception:
            followers = None
        driver.quit()
        return {
            'followers': followers,
        }
