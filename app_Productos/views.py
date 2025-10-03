from django.shortcuts import render
def index(request):
    productos = [
        {"nombre": "Laptop Gamer", "precio": 1200.00, "sku": "LG-001"},
        {"nombre": "Teclado Mecánico", "precio": 90.50, "sku": "TM-002"},
        {"nombre": "Monitor Ultra HD", "precio": 450.75, "sku": "MU-003"},
    ]
    contexto = {
        'productos': productos
    }
    return render(request, 'index.html', contexto)
# Create your views here.
