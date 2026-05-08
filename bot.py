import telebot
import yt_dlp
import os

TOKEN = '8161621151:AAG6anMpeEkAn7B-eBuDu8g0p_OHfb3LiYc'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def download_video(message):
    url = message.text
    if "http" in url:
        bot.reply_to(message, "جاري التحميل... انتظر قليلاً")
        
        ydl_opts = {
            'format': 'best',
            'outtmpl': 'video.mp4',
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            with open('video.mp4', 'rb') as video:
                bot.send_video(message.chat.id, video)
            
            os.remove('video.mp4') # لحذف الملف بعد إرساله لتوفير المساحة
        except Exception as e:
            bot.reply_to(message, f"حدث خطأ: {e}")
    else:
        bot.reply_to(message, "أرسل لي رابطاً صالحاً من فضلك.")

print("البوت يعمل الآن...")
bot.polling()