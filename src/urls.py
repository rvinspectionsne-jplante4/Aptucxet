
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('submission/', views.submission, name='submissiom'),
    path('trustees/', views.trustees, name='trustees'),
    path('notice/', views.notice, name='trustees_notice'),
    path('', include('django.contrib.auth.urls')),
    path('register/', views.register_page, name='register'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
]
