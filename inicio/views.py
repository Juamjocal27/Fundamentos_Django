from django.shortcuts import render
from django.http import HttpResponse
from django.utils import timezone
# Create your views here.

# def indice(request):
#     return HttpResponse("Hola 👌🖐 Estás en la app 'inicio'.")

def indice(request):
    variable = "Python + Django"
    contexto = {
        "ahora": timezone.localtime(),
        "frutas": ["Manzana", "Pera", "Naranja", "Platano"],
        # "temas": ["extends/base", "blocks", "variables {{ }}", "tags {% %}", "for/if"],
        "modo": "practica",
        # "estado": ["rechazado", "pendiente", "proceso", "completado"],
        "estado": "estado", 
        "variable": variable,
    }
    # render(peticion, ruta plantilla, que mandar) donde esta la ruta de la plantilla,
    # Donde es la ubicación de la plantilla html
    # Que, son los datos que se enviaran a la plantilla y utilizara dentro de la plantilla
    return render(request, "inicio/inicio.html", contexto)

def acerca(request):
    return render(request, "inicio/acerca.html")

def temario(request):
    return render(request, "inicio/temario.html")

def pato(request):
    return HttpResponse("cuac 🦆")

def gato(request):
    return HttpResponse("miau 🐱")

def perro(request):
    return HttpResponse("wauuu 🐶")