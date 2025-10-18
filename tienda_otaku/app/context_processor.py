from django.db import OperationalError
from .models import Categoria

def categories_processor(request):
    try:
        categorias = Categoria.objects.all()
        return {'categorias': categorias}
    except OperationalError:
        # Si la tabla no existe aún, retornar lista vacía
        return {'categorias': []}