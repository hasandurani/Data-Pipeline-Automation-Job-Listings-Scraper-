import time
from datetime import datetime
import pandas as pd
import numpy as np
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def scrape_indeed_jobs():
    print("Setting up WebDriver...")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    base_url = "https://pk.indeed.com/jobs?q=Python+Developer&l=Pakistan"
    driver.get(base_url)
    print(f"Navigating to '{base_url}'...")

    try:
        popup_close_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.css-yi9ndv.e8ju0x51")))
        popup_close_button.click()
        print("Initial popup closed.")
    except TimeoutException:
        print("No initial popup found.")

    scraped_data = []
    num_pages_to_scrape = 5 

    for page_num in range(num_pages_to_scrape):
        print(f"\nScraping page {page_num + 1}...")
        
        try:
            job_list_container = wait.until(EC.presence_of_element_located((By.ID, "mosaic-jobResults")))
            job_cards = job_list_container.find_elements(By.CLASS_NAME, "job_seen_beacon")
            print(f"Found {len(job_cards)} job cards on this page.")

        except TimeoutException:
            print("Job cards did not load.")
            break

        for card in job_cards:
            try:
                title = card.find_element(By.CSS_SELECTOR, "a.jcs-JobTitle > span").text
                company = card.find_element(By.CSS_SELECTOR, "span[data-testid='company-name']").text
                location = card.find_element(By.CSS_SELECTOR, "div[data-testid='text-location']").text
                
                scraped_data.append({'Title': title, 'Company': company, 'Location': location})

            except NoSuchElementException:
                continue
        
        try:
            next_page_button = driver.find_element(By.CSS_SELECTOR, 'a[data-testid="pagination-page-next"]')
            next_page_button.click()
            print("Navigating to the next page...")
            time.sleep(3)
        except NoSuchElementException:
            print("\n'Next Page' button not found. This might be the last page.")
            break

    driver.quit()
    print("\nWebDriver has been closed.")

    if not scraped_data:
        print("No data was scraped. Check selectors or website structure might have changed.")
        return

    print(f"\nSuccessfully scraped {len(scraped_data)} jobs.")
    print("Cleaning the scraped data...")
    df = pd.DataFrame(scraped_data)
    
    df.drop_duplicates(inplace=True)
    df.replace('', np.nan, inplace=True)
    for col in df.columns:
        if df[col].dtype == 'object':
            df[col] = df[col].str.strip()
    df.fillna('Not Specified', inplace=True)
    
    print("Data cleaning complete. Here are the first few rows of cleaned data:")
    print(df.head())

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f'indeed_job_listings_{timestamp}.csv'
    df.to_csv(file_name, index=False, encoding='utf-8-sig')
    
    print(f"\nData successfully saved to '{file_name}'.")

if __name__ == "__main__":
    scrape_indeed_jobs()
