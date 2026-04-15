from django.urls import path
from .views import RegistroUsuarioView, PreciosMetalesView
from .views import LoginUsuarioView
from .views import comparar_precios
from .views import guardar_favorito
from .views import listar_favoritos
from .views import PerfilUsuarioView
from .views import eliminar_favorito
from . import views

urlpatterns = [
    path('registro/', RegistroUsuarioView.as_view(), name='registro-usuario'),
    path('metales/', PreciosMetalesView.as_view(), name='precios-metales'),
    path('login_usuario/', LoginUsuarioView.as_view(), name='login_usuario'),
    path('comparar/', comparar_precios),
    path('favoritos/', guardar_favorito, name='guardar_favorito'),
    path('favoritos/<int:usuario_id>/', listar_favoritos, name='listar_favoritos'),
    path('usuario/<int:usuario_id>/', PerfilUsuarioView.as_view(), name='perfil-usuario'),
    path('favoritos/eliminar/', eliminar_favorito, name='eliminar_favorito'),
    path('historial/<int:usuario_id>/', views.obtener_historial_busqueda, name='obtener_historial'),
    path('historial/guardar/', views.guardar_busqueda, name='guardar_busqueda'),
    path('historial/eliminar/<int:busqueda_id>/', views.eliminar_busqueda, name='eliminar_busqueda'),
    path('historial/limpiar/<int:usuario_id>/', views.limpiar_historial, name='limpiar_historial'),
]