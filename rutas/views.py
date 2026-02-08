from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.utils import timezone

# Create your views here.
def indice(request):
    return HttpResponse("Estas en rutas")

def ayuda(request):
    return HttpResponse(
        "Rutas disponibles: /rutas/hola/, /rutas/hola//, "
        "/rutas/suma///, /rutas/buscar/?q=..., /rutas/api/estado/"
    )

def hora_actual(request):
    ahora = timezone.localtime()
    return HttpResponse(f"🕒 Hora local: {ahora:%d-%m-%Y %H:%M:%S}")

def hola_mundo(request):
    return HttpResponse("Hola mundo, mi nombre es Jose Caparicona")

def hola(request):
    return HttpResponse("Hola Nadie")

def hola_nombre(request, nombre):
    return HttpResponse(f"Hola {nombre.upper()}")

def suma(request, a, b):
    return HttpResponse(f"La suma es: {a + b}")

def buscar(request):
    q = request.GET.get("q", "").strip()

    if not q:
        return HttpResponse("❗ Envía un query: /rutas/buscar/?q=django")
    return HttpResponse(f"🔎 Buscando: {q}")

def metodo(request):
    if request.method == "GET":
        return HttpResponse("Estás usando GET ✅")
    if request.method == "POST":
        return HttpResponse("Estás usando POST ✅")
    return HttpResponse(f"Método no manejado: {request.method}", status=405)

def api_estado(request):
    data = {
        "estado": "ok",
        "app": "rutas",
        "ruta": request.path,
        "metodo": request.method,
    }
    return JsonResponse(data)

def edad(request, edad):
    if edad < 0 or edad > 120:
        return HttpResponse(f"{edad} es edad inválida", status=400)
    return HttpResponse(f"<p>Edad válida: <strong>{edad}</strong> años</p>")

def tabla_n(request, n):
    tb_n = []
    for i in range(1, 11):
        tb_n.append(f"{i} × {n} = {i * n}")
    return HttpResponse(f"{"<br>".join(tb_n)}")

def par_impar(request, n):
    if n % 2 == 0:
        return HttpResponse(f"El número {n} es par")
    else:
        return HttpResponse(f"El número {n} es impar")