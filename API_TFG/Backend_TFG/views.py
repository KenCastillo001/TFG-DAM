from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UsuarioSerializer
from .services import obtener_precios_metales
from django.contrib.auth import authenticate
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Usuario
from django.contrib.auth.hashers import check_password
import requests
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from .api_clients.amazon import fetch_amazon
from .api_clients.aliexpress import fetch_aliexpress
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Producto, Favorito, Usuario  # Asegúrate de que los modelos estén bien importados
from .serializers import ProductoSerializer
from .models import Usuario
from .serializers import PerfilUsuarioSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.core.cache import cache
from django.utils import timezone
from .models import HistorialBusqueda
from .serializers import HistorialBusquedaSerializer
from .serializers import FavoritoSerializer


class RegistroUsuarioView(APIView):
    def post(self, request):
        serializer = UsuarioSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"mensaje": "Usuario registrado correctamente"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class PreciosMetalesView(APIView):
    def get(self, request):
        url = "https://live-metal-prices.p.rapidapi.com/v1/latest/XAU,XAG,PA,PL,GBP,EUR/EUR"

        headers = {
            "x-rapidapi-key": "03ed58282dmsh16c843a2580cf81p11a93ejsnc57cae8a45c6",
            "x-rapidapi-host": "live-metal-prices.p.rapidapi.com"
        }

        try:
            response = requests.get(url, headers=headers)
            data = response.json()

            # Puedes adaptar esto según la estructura exacta que recibes
            return Response({"rates": data})
        except Exception as e:
            print("❌ Error al obtener los precios:", e)
            return Response({"error": "No se pudieron obtener los precios"}, status=500)
    



class LoginUsuarioView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get('username')  # lo que envía el frontend
        password = request.data.get('password')

        try:
            user = Usuario.objects.get(usuario=username)  # campo 'usuario' en tu modelo

            if check_password(password, user.contraseña_hash):
                return Response({
                    'valid': True,
                    'id': user.id,
                    'nombre': user.nombre  # si tu modelo tiene un campo 'nombre'
                }, status=status.HTTP_200_OK)
            else:
                return Response({'valid': False}, status=status.HTTP_401_UNAUTHORIZED)

        except Usuario.DoesNotExist:
            return Response({'valid': False}, status=status.HTTP_401_UNAUTHORIZED)




@api_view(['GET'])
def comparar_precios(request):
    query = request.GET.get('q')
    if not query:
        return Response({"error": "Falta el parámetro 'q'"}, status=400)

    amazon = fetch_amazon(query)
    ali = fetch_aliexpress(query)
        
    
    print("ALIEXPRESS:", ali)
    print("AMAZON:", amazon)
    #print("ALIEXPRESS:", ali)
    return Response(amazon + ali )



@api_view(['POST'])
def guardar_favorito(request):
    data = request.data
    usuario_id = data.get('usuario_id')

    if not usuario_id:
        return Response({'error': 'Falta usuario_id'}, status=400)

    try:
        user = Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        return Response({'error': 'Usuario no encontrado'}, status=404)

    producto, _ = Producto.objects.get_or_create(
        url=data['url'],
        defaults={
            'source': data.get('source', ''),
            'name': data.get('name', ''),
            'price': data.get('price', 0),
            'vendor': data.get('vendor', ''),  # ✅ Esto evita el KeyError
            'image': data.get('image', ''),
        }
    )

    Favorito.objects.get_or_create(usuario=user, producto=producto)
    return Response({'success': True})

@api_view(['DELETE'])
def eliminar_favorito(request):
    usuario_id = request.query_params.get('usuario_id')
    producto_id = request.query_params.get('producto_id')

    print(f"🧨 Endpoint eliminar_favorito alcanzado - user: {usuario_id}, producto: {producto_id}")

    if not usuario_id or not producto_id:
        return Response({'error': 'Faltan parámetros'}, status=400)

    # 🔍 Log adicional para depuración
    print("📦 Favoritos existentes:")
    for fav in Favorito.objects.filter(usuario_id=usuario_id):
        print(f" - producto_id: {fav.producto_id}")

    try:
        favorito = Favorito.objects.get(usuario_id=usuario_id, producto_id=producto_id)
        favorito.delete()
        return Response({'success': True})
    except Favorito.DoesNotExist:
        return Response({'error': 'Favorito no encontrado'}, status=404)

    



@api_view(['GET'])
def listar_favoritos(request, usuario_id):
    try:
        usuario = Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        return Response({'error': 'Usuario no encontrado'}, status=404)

    favoritos = Favorito.objects.filter(usuario=usuario)
    serializer = FavoritoSerializer(favoritos, many=True)

    return Response(serializer.data)

class PerfilUsuarioView(APIView):
    def get(self, request, usuario_id):
        try:
            usuario = Usuario.objects.get(id=usuario_id)
            serializer = PerfilUsuarioSerializer(usuario)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Usuario.DoesNotExist:
            return Response({'error': 'Usuario no encontrado'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def obtener_historial_busqueda(request, usuario_id):
    try:
        usuario = Usuario.objects.get(id=usuario_id)
        historial = HistorialBusqueda.objects.filter(usuario=usuario)
        serializer = HistorialBusquedaSerializer(historial, many=True)
        return Response(serializer.data)
    except Usuario.DoesNotExist:
        return Response({'error': 'Usuario no encontrado'}, status=404)

@api_view(['POST'])
def guardar_busqueda(request):
    try:
        usuario = Usuario.objects.get(id=request.data.get('usuario_id'))
        historial = HistorialBusqueda.objects.create(
            usuario=usuario,
            query=request.data.get('query'),
            resultados_encontrados=request.data.get('resultados_encontrados'),
            fuente=request.data.get('fuente', 'general')
        )
        serializer = HistorialBusquedaSerializer(historial)
        return Response(serializer.data, status=201)
    except Usuario.DoesNotExist:
        return Response({'error': 'Usuario no encontrado'}, status=404)
    except Exception as e:
        return Response({'error': str(e)}, status=400)

@api_view(['DELETE'])
def eliminar_busqueda(request, busqueda_id):
    try:
        busqueda = HistorialBusqueda.objects.get(id=busqueda_id)
        busqueda.delete()
        return Response(status=204)
    except HistorialBusqueda.DoesNotExist:
        return Response({'error': 'Búsqueda no encontrada'}, status=404)

@api_view(['DELETE'])
def limpiar_historial(request, usuario_id):
    try:
        usuario = Usuario.objects.get(id=usuario_id)
        HistorialBusqueda.objects.filter(usuario=usuario).delete()
        return Response(status=204)
    except Usuario.DoesNotExist:
        return Response({'error': 'Usuario no encontrado'}, status=404)