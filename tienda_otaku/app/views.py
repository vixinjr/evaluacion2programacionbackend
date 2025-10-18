from django.shortcuts import render, get_object_or_404
from .models import Producto, Categoria

def inicio(request):
    productos = Producto.objects.all()
    return render(request, 'inicio.html', {
        'productos': productos
    })

def productos_por_categoria(request, categoria_slug):
    # Por ahora solo retornamos una página básica
    return render(request, 'productos_categoria.html')

def productos_por_serie(request, serie):  # ← Este nombre debe coincidir con la URL
    productos = Producto.objects.filter(serie_anime=serie)
    serie_nombre = dict(Producto.SERIES_ANIME).get(serie, serie)
    return render(request, 'productos_serie.html', {
        'productos': productos,
        'serie_nombre': serie_nombre
    })

def detalle_producto(request, producto_id):  # ← Este nombre debe coincidir con la URL
    producto = get_object_or_404(Producto, id=producto_id)
    return render(request, 'detalle_producto.html', {
        'producto': producto
    })