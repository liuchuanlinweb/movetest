from django.urls import path
from django.urls import URLPattern, URLResolver
from . import views

urlpatterns: list[URLResolver | URLPattern] = [
   path('signup/', views.signup, name='accounts.signup'),
   path('login/', views.login, name='accounts.login'),
   path('logout/', views.logout, name='accounts.logout'),
   path('orders/', views.orders, name='accounts.orders'),
]