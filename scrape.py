import selenium.webdriver as webdriver
from selenium.webdriver.chrome.service import Service
 
def scrape_website(website):
    print("launching chrome browser...")

    chrome_driver_path = ""
    option = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=Service(chrome_driver_path), options=option)

    try:
        driver.get(website)
        print("opened website successfully")
        html = driver.page_source

        return html
    finally:
        driver.quit()
        print("browser closed successfully")
