import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from config import USER_AGENT, SELENIUM_DRIVER_PATH

def get_soup(url):
    headers = {"User-Agent": USER_AGENT}
    response = requests.get(url, headers=headers)
    return BeautifulSoup(response.content, 'html.parser')

def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument(f"user-agent={USER_AGENT}")
    driver = webdriver.Chrome(options=options)
    return driver