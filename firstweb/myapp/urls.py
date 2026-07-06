from django.urls import path
from .views import Home, About

urlpatterns = [
    path('', Home),
    path('about', About),
    path('about/about', About),
]