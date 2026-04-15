from django.db import models
from django.contrib.auth.hashers import make_password
from django.db import models
from django.contrib.auth.models import User  # o tu modelo personalizado

class Usuario(models.Model):
    nombre = models.CharField(max_length=100)
    usuario = models.CharField(max_length=50, unique=True)
    telefono = models.CharField(max_length=15, blank=True)
    contraseña_hash = models.CharField(max_length=255)  # Renombrado para ocultar el hashing
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    

    def save(self, *args, **kwargs):
        if not self.pk or not self.contraseña_hash.startswith('pbkdf2_'):
            self.contraseña_hash = make_password(self.contraseña_hash)
        super().save(*args, **kwargs)



    def __str__(self):
        return self.usuario

    

class Producto(models.Model):
    source = models.TextField()
    name = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    vendor = models.TextField(null=True, blank=True)
    image = models.URLField()
    url = models.URLField(unique=True)

    def __str__(self):
        return self.name
    
    class Meta:
        db_table = 'producto'

class Favorito(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    fecha_guardado = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'favorito'

class HistorialBusqueda(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='busquedas')
    query = models.CharField(max_length=255)
    fecha_busqueda = models.DateTimeField(auto_now_add=True)
    resultados_encontrados = models.IntegerField(default=0)
    fuente = models.CharField(max_length=50, default='general')  # 'amazon', 'aliexpress', 'general'

    class Meta:
        ordering = ['-fecha_busqueda']
        verbose_name = 'Historial de Búsqueda'
        verbose_name_plural = 'Historial de Búsquedas'

    def __str__(self):
        return f"{self.usuario.usuario} - {self.query} - {self.fecha_busqueda}"
