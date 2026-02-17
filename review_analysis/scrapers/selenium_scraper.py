import time
from typing import List
from datetime import datetime

try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.common.exceptions import WebDriverException
    from webdriver_manager.chrome import ChromeDriverManager
except Exception:
    webdriver = None

from review_analysis.models.review_models import Review


def _init_driver(headless: bool = True):
    if webdriver is None:
        raise RuntimeError("Selenium or webdriver-manager not installed")

    options = Options()
    if headless:
        options.add_argument('--headless=new')
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    try:
        driver = webdriver.Chrome(ChromeDriverManager().install(), options=options)
    except WebDriverException as e:
        # Try fallback instantiation
        driver = webdriver.Chrome(options=options)
    return driver


def scrape_with_selenium(url: str, max_reviews: int = 200) -> List[Review]:
    """Attempt to scrape reviews using Selenium for dynamic sites.

    Returns a list of `Review` objects. Raises RuntimeError if Selenium not available.
    """
    if webdriver is None:
        raise RuntimeError("Selenium not available in environment")

    driver = None
    try:
        driver = _init_driver(headless=True)
        driver.set_page_load_timeout(30)
        driver.get(url)
        time.sleep(2)

        reviews: List[Review] = []

        page_source = driver.page_source
        # Simple heuristics: if this is an Amazon product, try to open the reviews page
        if 'amazon.' in url:
            # Try to open the "See all reviews" link
            try:
                all_reviews = driver.find_elements('xpath', "//a[contains(@data-hook,'see-all-reviews-link-foot') or contains(text(),'See all reviews')]")
                if all_reviews:
                    all_reviews[0].click()
                    time.sleep(2)
            except Exception:
                pass

            # Scroll and collect review blocks
            last_height = driver.execute_script('return document.body.scrollHeight')
            while len(reviews) < max_reviews:
                elems = driver.find_elements('xpath', "//div[@data-hook='review']")
                for el in elems:
                    try:
                        text_el = el.find_element('xpath', ".//span[@data-hook='review-body']")
                        text = text_el.text.strip()
                    except Exception:
                        text = ''
                    try:
                        rating_el = el.find_element('xpath', ".//i[@data-hook='review-star-rating' or contains(@class,'a-icon-star')]")
                        rating_text = rating_el.text.strip()
                        rating = float(rating_text.split()[0])
                    except Exception:
                        rating = 0.0
                    try:
                        name_el = el.find_element('xpath', ".//span[@class='a-profile-name']")
                        name = name_el.text.strip()
                    except Exception:
                        name = 'Anonymous'

                    if text:
                        review = Review(
                            text=text,
                            rating=rating,
                            date=datetime.now(),
                            reviewer_name=name,
                            verified_purchase=False,
                            helpful_votes=0,
                            website='Amazon',
                            product_url=url
                        )
                        reviews.append(review)
                        if len(reviews) >= max_reviews:
                            break

                # Try to click next page of reviews
                try:
                    nxt = driver.find_elements('xpath', "//li[@class='a-last']/a")
                    if nxt:
                        nxt[0].click()
                        time.sleep(2)
                    else:
                        driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
                        time.sleep(1)
                except Exception:
                    break

                new_height = driver.execute_script('return document.body.scrollHeight')
                if new_height == last_height:
                    break
                last_height = new_height

            return reviews

        # Generic fallback: try to find common review blocks
        elems = driver.find_elements('xpath', "//div[contains(@class,'review') or contains(@data-hook,'review')]")
        for el in elems[:max_reviews]:
            try:
                text = el.text.strip()
                rating = 0.0
                name = 'Anonymous'
                review = Review(text=text, rating=rating, date=datetime.now(), reviewer_name=name,
                                verified_purchase=False, helpful_votes=0, website='Generic', product_url=url)
                reviews.append(review)
            except Exception:
                continue
        return reviews

    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
