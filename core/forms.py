from django import forms
import time

class ContactForm(forms.Form):
    name = forms.CharField(label="Имя", max_length=100)
    telegram = forms.CharField(label="Telegram", max_length=100, help_text="например, @username")
    message = forms.CharField(label="Сообщение", widget=forms.Textarea, max_length=2000)

    #антиспам
    honey = forms.CharField(required=False, widget=forms.HiddenInput)  # должно быть пустым
    ts = forms.IntegerField(widget=forms.HiddenInput)  # время показа формы (unix)