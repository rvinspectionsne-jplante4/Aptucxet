from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class BlogForm(forms.Form):
    title = forms.CharField(label='Title', max_length=50,
                widget=forms.Textarea(
                    attrs={ 'class':'contact-textarea', 'cols': 20, 'rows':1}))
    author = forms.CharField(label='Author', max_length=50,
                widget=forms.Textarea(
                    attrs={ 'class':'contact-textarea', 'cols': 20, 'rows':1}))
    email = forms.EmailField(label='Email', max_length=50,
                widget = forms.Textarea(
                    attrs={'class': 'contact-textarea', 'cols': 20, 'rows': 1}))
    content = forms.CharField(
                widget=forms.Textarea(
                    attrs={'class':'contact-textarea','rows': 10, 'cols': 50, }),
                    max_length=500)
    image = forms.ImageField(label='Image', required=False,
                widget=forms.ClearableFileInput(attrs={'class': 'form-control','rows':1,'cols':60}))

class ContactForm(forms.Form):
    name = forms.CharField(label='Name', max_length=20,
            widget=forms.Textarea(
                 attrs={'class': 'contact-textarea', 'cols': 15, 'rows': 1}))
    unit = forms.CharField(label='Unit Number', max_length=3,
            widget=forms.Textarea(
                  attrs={'class': 'contact-textarea', 'cols': 5, 'rows': 1}))
    email = forms.EmailField(label='Email', max_length=30,
            widget=forms.Textarea(
                  attrs={'class': 'contact-textarea', 'cols': 15, 'rows': 1}))
    message = forms.CharField(label="Message", max_length=500,
            widget=forms.Textarea(
                attrs={'class': 'contact-textarea', 'rows': 5, 'cols': 40, }))

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    phone_no = forms.CharField(max_length = 20, required=False)
    first_name = forms.CharField(max_length = 20)
    last_name = forms.CharField(max_length = 20)
    class Meta:
        model = User
        fields = ['username', 'email', 'phone_no', 'password1', 'password2', 'first_name', 'last_name']