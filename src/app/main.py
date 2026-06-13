from src.sender.sender import Sender

if __name__ == "__main__":
    print("Переход в профиль VK")
    sender_vk = Sender()

    sender_vk.sendMessage("Избранное", "Тестирование VK-бота!!")
    

