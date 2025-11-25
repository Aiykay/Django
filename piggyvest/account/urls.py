# account/urls.py
from django.urls import path, include
from . import views


urlpatterns = [
    path('', views.newsletter_view, name='newsletter'),        # http://127.0.0.1:8000/account/
    path('newsletter/', views.newsletter_view, name='newsletter2'),  # http://127.0.0.1:8000/account/newsletter/
    path('AboutMe/', views.AboutMe_view, name='AboutMe'),  # http://127.0.0.1:8000/account/AboutMe/
]