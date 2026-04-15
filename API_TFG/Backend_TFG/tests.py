from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Usuario, Producto, Favorito
from django.utils import timezone

class UsuarioModelTest(TestCase):
    def setUp(self):
        """Configuración inicial para los tests"""
        self.usuario_data = {
            'nombre': 'Test User',
            'usuario': 'testuser',
            'telefono': '123456789',
            'contraseña_hash': 'password123'
        }
        self.usuario = Usuario.objects.create(**self.usuario_data)

    def test_crear_usuario(self):
        """Test para verificar la creación correcta de un usuario"""
        self.assertEqual(self.usuario.nombre, 'Test User')
        self.assertEqual(self.usuario.usuario, 'testuser')
        self.assertEqual(self.usuario.telefono, '123456789')
        self.assertTrue(self.usuario.contraseña_hash.startswith('pbkdf2_'))
        self.assertIsNotNone(self.usuario.fecha_creacion)

    def test_usuario_unique(self):
        """Test para verificar que el nombre de usuario es único"""
        with self.assertRaises(Exception):
            Usuario.objects.create(
                nombre='Another User',
                usuario='testuser',  # Mismo usuario que ya existe
                telefono='987654321',
                contraseña_hash='password456'
            )

    def test_usuario_str(self):
        """Test para verificar el método __str__"""
        self.assertEqual(str(self.usuario), 'testuser')

    def test_telefono_opcional(self):
        """Test para verificar que el teléfono es opcional"""
        usuario_sin_telefono = Usuario.objects.create(
            nombre='No Phone User',
            usuario='nophone',
            contraseña_hash='password123'
        )
        self.assertEqual(usuario_sin_telefono.telefono, '')

    def test_actualizar_usuario(self):
        """Test para verificar la actualización de un usuario"""
        self.usuario.nombre = 'Updated Name'
        self.usuario.save()
        usuario_actualizado = Usuario.objects.get(usuario='testuser')
        self.assertEqual(usuario_actualizado.nombre, 'Updated Name')

    def test_contraseña_hashing(self):
        """Test para verificar que la contraseña se hashea correctamente"""
        self.assertTrue(self.usuario.contraseña_hash.startswith('pbkdf2_'))
        self.assertNotEqual(self.usuario.contraseña_hash, 'password123')

class FavoritoModelTest(TestCase):
    def setUp(self):
        """Configuración inicial para los tests de favoritos"""
        # Crear usuario
        self.usuario = Usuario.objects.create(
            nombre='Test User',
            usuario='testuser',
            contraseña_hash='password123'
        )
        
        # Crear producto
        self.producto = Producto.objects.create(
            source='test_source',
            name='Test Product',
            price=99.99,
            vendor='Test Vendor',
            image='http://test.com/image.jpg',
            url='http://test.com/product'
        )

    def test_crear_favorito(self):
        """Test para verificar la creación de un favorito"""
        favorito = Favorito.objects.create(
            usuario=self.usuario,
            producto=self.producto
        )
        self.assertEqual(favorito.usuario, self.usuario)
        self.assertEqual(favorito.producto, self.producto)
        self.assertIsNotNone(favorito.fecha_guardado)

    def test_eliminar_usuario_cascade(self):
        """Test para verificar que al eliminar un usuario se eliminan sus favoritos"""
        Favorito.objects.create(usuario=self.usuario, producto=self.producto)
        self.usuario.delete()
        self.assertEqual(Favorito.objects.count(), 0)
