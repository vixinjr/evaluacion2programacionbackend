from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('categoria/<slug:categoria_slug>/', views.productos_por_categoria, name='productos_categoria'),
    path('serie/<str:serie>/', views.productos_por_serie, name='productos_serie'),  
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
]