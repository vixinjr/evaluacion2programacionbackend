from django.contrib import admin
from .models import Categoria, Producto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'slug']
    prepopulated_fields = {'slug': ('nombre',)}
    search_fields = ['nombre']

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'stock', 'categoria', 'serie_anime', 'fecha_creacion']
    list_filter = ['categoria', 'serie_anime', 'fecha_creacion']
    search_fields = ['nombre', 'descripcion']
    list_editable = ['precio', 'stock']
    
    # Texto de ayuda para el campo precio
    fieldsets = (
        (None, {
            'fields': ('nombre', 'precio', 'stock', 'descripcion')
        }),
        ('Media', {
            'fields': ('imagen',),
            'description': 'Selecciona una imagen para el producto'
        }),
        ('Categorización', {
            'fields': ('categoria', 'serie_anime'),
            'description': 'Clasifica el producto por categoría y serie'
        }),
    )
    
    # Agregar texto de ayuda específico para precio
    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['precio'].help_text = 'Usa punto (.) o coma (,) para decimales. Ejemplo: 25.50 o 25,50'
        return form