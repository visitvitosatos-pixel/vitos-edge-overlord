import os
import telebot

TOKEN = os.environ.get('TELEGRAM_TOKEN')
bot = telebot.TeleBot(TOKEN)

def calculate_edge_logic(prob, odds_american):
    if odds_american > 0:
        implied_prob = 100 / (odds_american + 100)
    else:
        implied_prob = abs(odds_american) / (abs(odds_american) + 100)
    edge = prob - (implied_prob * 100)
    return round(edge, 2)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "🤖 **Edge-Overlord v1.2 на связи!**\nиши: оманда, роцент, эф (напр: Jazz, 58, -107)")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        data = message.text.split(',')
        name, prob, odds = data[0].strip(), float(data[1].strip()), float(data[2].strip())
        edge = calculate_edge_logic(prob, odds)
        res = f"📊 **{name}**\n🎯 Prob: {prob}%\n💰 Edge: {edge}%\n"
        res += "🚀 **!**" if edge > 5 else "❌ **С.**"
        bot.reply_to(message, res)
    except:
        bot.reply_to(message, "шибка! ормат: оманда, роцент, эф")

if __name__ == '__main__':
    bot.polling(none_stop=True)
