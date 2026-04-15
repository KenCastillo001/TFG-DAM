from rest_framework import serializers
from .models import Usuario
from .models import Producto
from .models import Favorito
from .models import HistorialBusqueda

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'
        
        
        


class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'name', 'price', 'vendor', 'image', 'url', 'source']

from .models import Favorito

class FavoritoSerializer(serializers.ModelSerializer):
    producto_id = serializers.IntegerField(source='producto.id')
    name = serializers.CharField(source='producto.name')
    price = serializers.DecimalField(source='producto.price', max_digits=10, decimal_places=2)
    vendor = serializers.CharField(source='producto.vendor', allow_null=True)
    image = serializers.URLField(source='producto.image')
    url = serializers.URLField(source='producto.url')
    source = serializers.CharField(source='producto.source')

    class Meta:
        model = Favorito
        fields = ['id', 'name','producto_id', 'price', 'vendor', 'image', 'url', 'source']


# Para mostrar datos de perfil (sin contraseña)
class PerfilUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'nombre', 'usuario', 'telefono', 'fecha_creacion']

class HistorialBusquedaSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistorialBusqueda
        fields = ['id', 'query', 'fecha_busqueda', 'resultados_encontrados', 'fuente']
        read_only_fields = ['fecha_busqueda']
