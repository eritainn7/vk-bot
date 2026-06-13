from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
from dotenv import load_dotenv

class Sender:
    def __init__(self):
        load_dotenv()

        firefox_options = Options()
        firefox_options.add_argument('--headless') 
        firefox_options.add_argument("--profile")
        firefox_options.add_argument(os.getenv('BROWSER_PROFILE'))

        self.driver = webdriver.Firefox(options=firefox_options)
        self.driver.get(os.getenv('AUTH_FORM'))
        
    def __goToMessages(self):
        self.driver.get(os.getenv('MESSAGES'))


    def sendMessage(self, fullname: str, text: str):
        self.__goToMessages()

        input_search_chat = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(("css selector", os.getenv('INPUT_SEARCH_CHAT')))
        )
        input_search_chat.send_keys(fullname)

        try:
            found_chat = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(("css selector", os.getenv('FOUND_CHAT')))
            )
            found_chat.click()
        except:
            print("Данный пользователь не найден!")

        input_messages = self.driver.find_element("css selector", os.getenv('INPUT_MESSAGES'))
        input_messages.send_keys(text)


        send_msg_btn = self.driver.find_element("css selector", os.getenv('SEND_MSG_BTN'))
        send_msg_btn.click()

    def getDriver(self):
        return self.driver