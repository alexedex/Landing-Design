from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .forms import ContactForm
from .utils import send_telegram_message
import time

MIN_SECONDS = 3

from django.shortcuts import render

def home(request):
    projects = [
        {"title": "Игровой геймпад", "tags": ["Ozon/WB/YM","Карточки товаров","Игровые устройства"], "img": "portfolio/геймпад.png"},
        {"title": "Дрель", "tags": ["Ozon/WB/YM","Карточки товаров","Инструменты"], "img": "portfolio/дрель.png"},
        {"title": "Кашпо", "tags": ["Ozon/WB/YM","Карточки товаров","Растения"], "img": "portfolio/кашпо.png"},
        {"title": "Консоль", "tags": ["Ozon/WB/YM","Карточки товаров","Игровые устройства"], "img": "portfolio/консоль.png"},
        {"title": "Игрушка лабубу", "tags": ["Ozon/WB/YM","Карточки товаров","Детские товары"], "img": "portfolio/лабуба.png"},
        {"title": "Настольная лампа", "tags": ["Ozon/WB/YM","Карточки товаров","Освещение"], "img": "portfolio/лампа.png"},
        {"title": "Эфирное масло", "tags": ["Ozon/WB/YM","Карточки товаров","Парфюмерия"], "img": "portfolio/масло.png"},
        {"title": "Свитер для кошек", "tags": ["Ozon/WB/YM","Карточки товаров","Товары для животных"], "img": "portfolio/свитер.png"},
        {"title": "Налобный фонарь", "tags": ["Ozon/WB/YM","Карточки товаров","Освещение"], "img": "portfolio/фонарь.png"},
    ]
    return render(request, "home.html", {"projects": projects})




def about(request):
    return render(request,"about.html")

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .utils import send_telegram_message
import time

MIN_SECONDS = 3  # меньше 3 сек — подозрительно

def contacts(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            # Проверка honeypot
            if data.get("honey"):
                messages.error(request, "Похоже на спам. Попробуйте ещё раз.")
                return redirect("contacts")

            # Проверка времени заполнения
            try:
                started = int(data.get("ts", 0))
            except (TypeError, ValueError):
                started = 0
            if started <= 0 or (time.time() - started) < MIN_SECONDS:
                messages.error(request, "Слишком быстро отправлено. Попробуйте ещё раз.")
                return redirect("contacts")

            # Всё ок — отправляем
            text = (
                "<b>Новая заявка с сайта</b>\n"
                f"Имя: {data['name']}\n"
                f"Telegram: {data['telegram']}\n"
                f"Сообщение:\n{data['message']}"
            )
            ok = send_telegram_message(text)
            if ok:
                messages.success(request, "Спасибо! Заявка отправлена. Я свяжусь с вами в Telegram.")
            else:
                messages.error(request, "Не удалось отправить сообщение в Telegram. Попробуйте позже.")
            return redirect("contacts")
    else:
        form = ContactForm(initial={"ts": int(time.time())})

    return render(request, "contacts.html", {"form": form})
