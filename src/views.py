import email
from django.shortcuts import render
from datetime import datetime, date
from django.shortcuts import render
from django.core.mail import send_mail

def home(request):
    current_user = "Jerry Plante"
    return render(request, "home.html",
                  {'login': current_user})


def blog(request):
    return render(request, "blog.html")

def contact(request):
    return render(request, "contact.html")

def submission(request):
    return render(request, "submission.html")