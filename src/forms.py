from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column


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

class TrusteeForm(forms.Form):
    title = forms.CharField(label='Title', max_length=50,
                widget=forms.Textarea(
                    attrs={ 'class':'contact-textarea', 'cols': 20, 'rows':1}))
    content = forms.CharField(
                widget=forms.Textarea(
                    attrs={'class':'contact-textarea','rows': 10, 'cols': 50, }),
                    max_length=500)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)
        self.helper.add_input(Submit('submit', 'Submit', css_class='mt-4 btn-primary'))
        self.helper.layout = Layout(
     Row (
         Column('title', css_class='form-group col-md-5 mb-2'),
                Column("content", css_class='form-group col-md-5 mb-2')
            )
        )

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

#use crispy forms for register
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField()
    first_name = forms.CharField(max_length = 20)
    last_name = forms.CharField(max_length = 20)
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'first_name', 'last_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper(self)

        self.helper.form_method = 'POST'
        self.helper.form_class = 'form-horizontal'
        self.helper.label_class = 'col-sm-3'
        self.helper.field_class = 'col-sm-9'
        self.fields['username'].help_text = None
        self.fields['password1'].help_text = 'At least 8 characters'
        self.fields['password2'].help_text = None
        self.helper.layout = Layout(
     Row (
         Column('username', css_class='form-group col-md-5 mb-2'),
                Column("email", css_class='form-group col-md-5 mb-2')
            ),
            Row(
         Column("password1",css_class='form-group col-md-5 mb-2'),
                Column("password2",css_class='form-group col-md-5 mb-2'),
            ),
            Row(
         Column("first_name",css_class='form-group col-md-5 mb-2'),
                Column("last_name",css_class='form-group col-md-5 mb-2'),
            )
        )
        self.helper.add_input(Submit('submit', 'Register', css_class='mt-4 btn-primary'))