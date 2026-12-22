from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

def wait_element(browser, delay=5, by=By.CSS_SELECTOR, value=None):
    return WebDriverWait(browser, delay).until(
        EC.presence_of_element_located((by, value))
    )

## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

options = ChromeOptions()
options.add_argument('--headless')

driver = Chrome(options=options)
driver.get('https://habr.com/ru/all/')

article_block = wait_element(driver, value='div.tm-articles-list')
article_list = article_block.find_elements(By.CSS_SELECTOR, 'article.tm-articles-list__item')

links = []
for article in article_list:
    link = wait_element(article, value='a.tm-title__link').get_attribute('href')
    links.append(link)

for link in links:
    driver.get(link)
    article_body = wait_element(driver, value='div.article-body')
    p_blocks = article_body.find_elements(By.CSS_SELECTOR, 'p')

    has_match = False
    for p in p_blocks:
        text_block = p.text.lower()
        for word in KEYWORDS:
            if word in text_block:
                has_match = True
                break
        if has_match:
            break

    if has_match:
        title = wait_element(driver, value='h1').text.strip()
        date = wait_element(driver, value='time').get_attribute('title')
        print(f'{date[:10]} - {title} - {link}')