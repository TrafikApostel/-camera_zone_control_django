import base64
import json
import os
import time

from django.shortcuts import get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
import cv2
import telebot
bot = telebot.TeleBot("8328909800:AAFj-R5NFFLgfOLv6SOiMT9-r-MTD0afgYA", parse_mode=None)
UPLOAD_DIR = 'media/photos/'
def index(request):
    print('------')
    # 1. Получаем все задачи для отображения
    if request.method == "POST":
        image_file = request.FILES.get("image")
        if image_file:
            with open("alert_frame.jpg", "wb") as f:
                for chunk in image_file.chunks():
                    f.write(chunk)
        bot.send_photo(chat_id=1845957426, photo=open("alert_frame.jpg", "rb"),caption='тревога!')
        return redirect("index")
    else:
        return render(request, "todo/index.html")