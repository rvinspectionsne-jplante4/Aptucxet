import email
from django.shortcuts import render
from datetime import datetime, date
from django.shortcuts import render
from django.core.mail import send_mail
from django.template.defaulttags import csrf_token

from .models import BlogEntries
from .forms import BlogForm
from .forms import ContactForm

def home(request):
    current_user = "Jerry Plante"
    return render(request, "home.html",
                  {"gradient1": "#5798c9ad", "gradient2": "#3b41f521"})

def blog(request):
    ls = BlogEntries.objects.all()
    return render(request, "blog.html",
                  {"gradient1": "#a73bf5ba", "gradient2": "#a43bf51a", "ls": ls})
def contact(request):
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
                          {"gradient1": "#00000069", "gradient2": "#0000001a","from": "contact"})

    form = ContactForm()
    return render(request, "contact.html",
                                    {"form": form,
                                     "gradient1": "#5798c9ad", "gradient2": "#3b41f521"})

def submission(request):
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
            unit = form.cleaned_data['unit']
            content = form.cleaned_data['content']
            image = form.cleaned_data['image']
            long = f"Title - {title}\nAuthor - {author}\nEmail - {address}\nUnit - {unit}\n"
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
                            blog_unit=unit,
                            blog_email=address,
                            blog_content=content,
                            blog_image=image,
                            blog_approved=False)

            c.save()
            print("database entry made")
            return render(request, "success.html",
                {"gradient1": "#00000069", "gradient2": "#0000001a","from": "submission"})

    form = BlogForm()
    return render(request, "submission.html",
                      {"form": form,
                       "gradient1": "#00000069", "gradient2": "#0000001a"})

def success(request):
    return render(request, "success.html",
                  {"gradient1": "#5798c9ad", "gradient2": "#3b41f521"})
