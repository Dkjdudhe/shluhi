import random
import telebot
from telebot import types

bot = telebot.TeleBot('5002585616:AAFU4Uk-woudJ28jXtuZ7tEWz76JmT0krg0/test')
user_states = {}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton('проверить на шлюху', callback_data='shluha')
    markup.row(btn1)
    user_name = message.from_user.first_name
    bot.send_message(
        message.chat.id, 
        f'👋 Привет, {user_name}!\n\n ты попал в бота шлюхометр, нажми на кнопку ниже и введи имя',
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == 'shluha':
        user_states[call.from_user.id] = 'waiting_for_name'
        bot.send_message(call.message.chat.id, "Введите имя для проверки:")

@bot.message_handler(func=lambda message: True)
def check_name(message):
    if user_states.get(message.from_user.id) == 'waiting_for_name':
        name = message.text
        percentage = random.randint(0, 100)
        
        bot.send_message(message.chat.id, f"{name} — {percentage}% шлюха")
        user_states[message.from_user.id] = None

bot.infinity_polling(none_stop=True, interval=0)
