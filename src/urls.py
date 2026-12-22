
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('submission/', views.submission, name='submissiom'),
    path('success/', views.success, name='success'),
    path('', include('django.contrib.auth.urls')),
    path('register/', views.registerPage, name='register'),
    path('login/', views.loginPage, name='login'),
]
