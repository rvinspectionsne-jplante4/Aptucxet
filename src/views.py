from selectors import SelectSelector

import requests
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import BlogEntries
from .models import TrusteesEntries
from .forms import BlogForm, UserRegisterForm
from .forms import ContactForm
from .forms import TrusteeForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .weather import fetch_weather

def weather():
    wx_data = fetch_weather("02532")
    desc = wx_data['weather'][0]['description']
    temp = round(((wx_data['main']['temp'] - 273.15)*9/5)+32,)
    return(desc, temp)

@login_required
def home(request):
    desc,temp = weather()
    return render(request, "home.html", {"wx":desc,"temp": temp})

def register_page(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')
            messages.success(request, f'Your account has been created ! You are now able to log in')
            send_mail('New Aptucxet User ',
                      username,
                       email,
                      ['rvinspectionsne@gmail.com'],
                       fail_silently=False,
                      )
            return redirect('login')
    else:
        form = UserRegisterForm()

    desc,temp = weather()
    return render(request, 'registration/register.html',
                  {"gradient1": "#a73bf526", "gradient2": "#3b85f50d",
                   'form': form,
                   'title':'register here',
                   "wx":desc,"temp": temp})

def login_page(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            # Check if a user with the provided username exists
            if not User.objects.filter(username=username).exists():
                # Display an error message if the username does not exist
                messages.error(request, 'Invalid Username')
                return redirect('/login/')

            user = authenticate(username=username, password=password)

            if user is None:
                # Display an error message if authentication fails (invalid password)
                messages.error(request, "Invalid Password")
                return redirect('/login/')
            else:
                login(request, user)
                return redirect('/home/')

        return render(request, 'registration/login.html')

    else:
        form = AuthenticationForm()

    desc,temp = weather()
    return render(request, "registration/login.html", {"form": form, "wx":desc,"temp": temp})

def blog(request):
    ls = BlogEntries.objects.all()
    desc,temp = weather()
    return render(request, "blog.html",
                  {"gradient1": "#f9ee8e00", "gradient2": "#f9ee8e45",
                   "ls": ls,
                   "wx":desc,"temp": temp})

def notice(request):
    desc,temp = weather()
    if request.method == "POST":
        form = TrusteeForm(request.POST)
        # print(request.POST)
        if form.is_valid():
            # create an email
            title = form.cleaned_data['title']
            content = form.cleaned_data['content']
            c = TrusteesEntries.objects.create(t_title=title, t_content=content)
            c.save()
            ls = TrusteesEntries.objects.all()
            return render(request, "trustees.html",
                      {"gradient1": "#00000069", "gradient2": "#0000001a",
                       "ls": ls,
                       "wx": desc, "temp": temp})

    form = TrusteeForm()
    return render(request, "notice.html",
                  {"form": form,
                   "gradient1": "#00000069", "gradient2": "#0000001a",
                   "wx": desc, "temp": temp})


def trustees(request):
    desc, temp = weather()
    ls = TrusteesEntries.objects.all()
    return render(request, "trustees.html",
                      {"gradient1": "#f9ee8e00", "gradient2": "#f9ee8e45",
                       "ls": ls,
                       "wx":desc,"temp": temp})

def contact(request):
    desc,temp = weather()
    if request.method == "POST":
        form = ContactForm(request.POST)
        # print(request.POST)
        if form.is_valid():
            # create an email
            name = form.cleaned_data['name']
            address = form.cleaned_data['email']
            unit = form.cleaned_data['unit']
            message = form.cleaned_data['message']
            long = f"Name - {name}\nEmail - {address}\nUnit - {unit}\nMessage - {message}"
            send_mail('New Aptucxet Contact Form',
                      long,
                      address,
                      ['rvinspectionsne@gmail.com'],
                      fail_silently=False,
                      )
            return render(request, "success.html",
                          {"gradient1": "#00000069", "gradient2": "#0000001a",
                           "from": "contact",
                           "wx":desc,"temp": temp})

    form = ContactForm()
    return render(request, "contact.html",
                                    {"form": form,
                                     "gradient1": "#5798c9ad", "gradient2": "#3b41f521",
                                     "wx":desc,"temp": temp})


def submission(request):
    desc,temp = weather()
    if request.method == "POST":
        print("in views.submission")
        form = BlogForm(request.POST, request.FILES)
        #print(request.POST)
        if form.is_valid():
            print("is valid")
            # create an email
            title = form.cleaned_data['title']
            author = form.cleaned_data['author']
            address = form.cleaned_data['email']
            content = form.cleaned_data['content']
            image = form.cleaned_data['image']
            long = f"Title - {title}\nAuthor - {author}\nEmail - {address}\n"
            print(long)
            send_mail('New Aptucxet Blog Entry ' + title,
                       long,
                       address,
                      ['rvinspectionsne@gmail.com'],
                       fail_silently=False,
                      )
            #create a record in the ContactsModel db
            c = BlogEntries.objects.create(blog_title=title,
                            blog_author=author,
                            blog_email=address,
                            blog_content=content,
                            blog_image=image,
                            blog_approved=False)

            c.save()
            print("database entry made")
            return render(request, "success.html",
                {"gradient1": "#00000069", "gradient2": "#0000001a",
                 "from": "submission",
                 "wx":desc,"temp": temp})

    form = BlogForm()
    return render(request, "submission.html",
                      {"form": form,
                       "gradient1": "#00000069", "gradient2": "#0000001a",
                       "wx":desc,"temp": temp})

def logout_page(request):
    logout(request)
    return redirect('home')

def success(request):
    desc,temp = weather()
    return render(request, "success.html",
                  {"gradient1": "#5798c9ad", "gradient2": "#3b41f521",
                   "wx":desc,"temp": temp})
