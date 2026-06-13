import os
from dotenv import load_dotenv
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from src.sender.sender import Sender
from src.ai.controller import AIController
import time

class Monitor:
    def __init__(self, driver: WebDriver, sender: Sender, ai_controller: AIController):
        load_dotenv()
        self.driver = driver
        self.sender = sender
        self.ai_controller = ai_controller

        self.UNREAD_CHATS = os.getenv('UNREAD_CHATS')
        self.MESSAGES = os.getenv('MESSAGES')
        self.TEXT_UNREAD_MSG = os.getenv('TEXT_UNREAD_MSG')
        self.FULLNAME = os.getenv('FULLNAME')

    def loop(self):
        while True:
            self.driver.get(self.MESSAGES)
            unread_chats_buttons = self.getCollectionUnreadChats()
            
            if len(unread_chats_buttons) > 0:
                self.handlingUnreadMessage(unread_chats_buttons[0])

            time.sleep(20)
    
    def getCollectionUnreadChats(self) -> list[WebElement]:

        BUTTON_UNREAD_CHATS = os.getenv('BUTTON_UNREAD_CHATS')
        
        all_buttons = WebDriverWait(self.driver, 60).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, BUTTON_UNREAD_CHATS))
        )
        
        unread_buttons = []

        for button in all_buttons:
                try:
                    button.find_element(
                        By.CSS_SELECTOR, 
                        self.UNREAD_CHATS
                    )
                    print("_____НОВОЕ СООБЩЕНИЕ!!!")
                    unread_buttons.append(button)
                                     
                except:
                    print("Нет непрочитанных сообщений в этом чате")

        return unread_buttons           
    
    def handlingUnreadMessage(self, chat_button: WebElement):
        chat_button.click()
        chat_url = self.driver.current_url
        
        msg_text = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, self.TEXT_UNREAD_MSG))
        )
        msg_text = msg_text[-1].text
        
        ai_answer = self.ai_controller.inputTextMessage(msg_text)
        
        self.driver.get(chat_url)
        fullname = self.__getFullName()

        self.sender.sendMessage(fullname=fullname, text=ai_answer)


    def __getFullName(self)->str:
        fullname = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, self.FULLNAME))
        )

        str_fullname = fullname[-1].text
        
        return str_fullname