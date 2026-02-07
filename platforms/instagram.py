# instagram.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from config import INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD

class InstagramExtractor:
    def extract(self, profile_url):
        driver = webdriver.Chrome()
        driver.get('https://www.instagram.com/accounts/login/')
        time.sleep(2)
        driver.find_element(By.NAME, 'username').send_keys(INSTAGRAM_USERNAME)
        driver.find_element(By.NAME, 'password').send_keys(INSTAGRAM_PASSWORD)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        time.sleep(5)
        driver.get(profile_url)
        time.sleep(3)
        try:
            followers = driver.find_element(By.XPATH, "//ul/li[2]/a/span").get_attribute('title')
            category = driver.find_element(By.XPATH, "//div[contains(text(),'Category')]").text
        except Exception:
            followers = category = None
        driver.quit()
        return {
            'email': None,  # Not available directly
            'followers': followers,
            'category': category,
        }
