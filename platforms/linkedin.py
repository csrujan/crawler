# linkedin.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD

class LinkedInExtractor:
    def extract(self, profile_url):
        driver = webdriver.Chrome()
        driver.get('https://www.linkedin.com/login')
        time.sleep(2)
        driver.find_element(By.ID, 'username').send_keys(LINKEDIN_EMAIL)
        driver.find_element(By.ID, 'password').send_keys(LINKEDIN_PASSWORD)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        time.sleep(5)
        driver.get(profile_url)
        time.sleep(3)
        try:
            followers = driver.find_element(By.XPATH, "//*[contains(text(),'followers')]").text
            headline = driver.find_element(By.CLASS_NAME, 'text-body-medium').text
        except Exception:
            followers = headline = None
        driver.quit()
        return {
            'followers': followers,
            'headline': headline,
        }
