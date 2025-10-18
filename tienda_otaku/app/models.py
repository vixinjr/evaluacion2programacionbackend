from django.db import models
from django.core.exceptions import ValidationError

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    class Meta:
        verbose_name_plural = "Categorías"
    
    def __str__(self):
        return self.nombre

class Producto(models.Model):
    SERIES_ANIME = [
        ('onepiece', 'One Piece'),
        ('naruto', 'Naruto'),
        ('dragonball', 'Dragon Ball'),
        ('demonslayer', 'Demon Slayer'),
        ('attackontitan', 'Attack on Titan'),
        ('myheroacademia', 'My Hero Academia'),
    ]
    
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='productos/')
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    serie_anime = models.CharField(max_length=50, choices=SERIES_ANIME)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    
    def clean(self):
        # Si el precio viene como string, convertir coma a punto
        if isinstance(self.precio, str):
            self.precio = self.precio.replace(',', '.')
    
    def __str__(self):
        return f"{self.nombre} - {self.get_serie_anime_display()}"