from main3 import TOKEN
import telebot
import requests
import pyttsx3

bot = telebot.TeleBot(TOKEN)
@bot.message_handler(commands=['start'])
def start_command(message):
    bot.send_message(message.chat.id, f'Привет, {message.from_user.username}! Я бот, который говорит цитаты Канни Веста')

@bot.message_handler(commands=['kanye'])
def kanye_command(voice):
    engine = pyttsx3.init()


    engine.save_to_file(requests.get('https://api.kanye.rest/').json()['quote'], 'test.mp3')
    engine.runAndWait()
    bot.send_voice(voice.chat.id, voice=open('test.mp3', 'rb'))


bot.infinity_polling()
