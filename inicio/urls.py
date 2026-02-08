from django.urls import path
from . import views

urlpatterns = [
    # path("", views.indice, name="indice"),
    path("", views.indice, name="inicio"),
    path("acerca/", views.acerca, name="acerca"), 
    path("temario/", views.temario, name="temario"),


    path("pato", views.pato, name="pato"),
    path("gato", views.gato, name="gato"),
    path("perro", views.perro, name="perro")
]