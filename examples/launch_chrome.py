from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time


def main():
    opts = Options()
    opts.add_argument("--start-maximized")
    # Uncomment the next line to run headless (no browser window)
    # opts.add_argument("--headless=new")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=opts)

    driver.get("https://www.example.com")
    print("Page title:", driver.title)
    time.sleep(5)
    driver.quit()


if __name__ == "__main__":
    main()
