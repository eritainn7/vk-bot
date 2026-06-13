import os
from dotenv import load_dotenv
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AIController:
    def __init__(self, driver: WebDriver):
        load_dotenv()
        self.driver = driver

        self.AI = os.getenv('AI')
        self.INPUT_MSG = os.getenv('INPUT_MSG')
        self.SEND_AI_MSG_BTN = os.getenv('SEND_AI_MSG_BTN')
        self.AI_LAST_ANSWER = os.getenv('AI_LAST_ANSWER')

    def inputTextMessage(self, text: str) -> str:
        self.driver.get(self.AI)

        input_msg = WebDriverWait(self.driver, 30).until(
            EC.element_to_be_clickable((By.TAG_NAME, self.INPUT_MSG))
        )
        input_msg.send_keys(text)

        send_button = self.driver.find_element(By.CSS_SELECTOR, self.SEND_AI_MSG_BTN)
        send_button.click()

        list_text_blocks = WebDriverWait(self.driver, 20).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, self.AI_LAST_ANSWER))
        )
        last_answer = list_text_blocks[-1]
        return last_answer.text
