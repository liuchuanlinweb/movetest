
from django.urls import path
from django.urls import URLPattern, URLResolver
from . import views

urlpatterns: list[URLResolver | URLPattern] = [

    path('', views.index, name="home.index"),
    path('about', views.about, name='home.about'),
]