from selenium import webdriver
from selenium.webdriver.common.by import By
class Getquote:
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=chrome_options)
    api_endpoint = "https://medium.com/@faizulansari/we-bet-professor-mosby-will-provide-you-with-so-much-love-ly-knowledge-efea552bd256"
    driver.get(url=api_endpoint)
    scrapped_data = driver.find_elements(By.CLASS_NAME, value="oi")
    ted_said = []
    for data in scrapped_data:
        ted_said.append(data.text)
    driver.close()