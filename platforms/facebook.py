# facebook.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from config import FACEBOOK_ACCESS_TOKEN

class FacebookExtractor:
    def extract(self, profile_url):
        driver = webdriver.Chrome()
        driver.get(profile_url)
        time.sleep(5)
        try:
            followers = driver.find_element(By.XPATH, "//*[contains(text(),'followers')]").text
        except Exception:
            followers = None
        driver.quit()
        return {
            'email': None,  # Not available directly
            'followers': followers,
        }
