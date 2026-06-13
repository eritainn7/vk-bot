from src.sender.sender import Sender
from src.ai.controller import AIController
from src.monitor.vk import Monitor

if __name__ == "__main__":
    sender_vk = Sender()
    driver = sender_vk.getDriver()

    ai_controller = AIController(driver)

    monitor_unreading_vk_chats = Monitor(driver=driver,
                                          sender=sender_vk, 
                                          ai_controller=ai_controller)
    
    monitor_unreading_vk_chats.loop()
