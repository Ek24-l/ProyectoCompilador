from django.urls import path
from . import views

urlpatterns = [
    path("Hola",views.main)
]