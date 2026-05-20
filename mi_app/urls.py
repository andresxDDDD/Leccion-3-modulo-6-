from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("contacto/", views.contacto, name="contacto"),
    path("contacto/exitoso/", views.contacto_exitoso, name="contacto_exitoso"),
    path("acerca/", views.acerca, name="acerca"),
]
