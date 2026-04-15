from django.test import TestCase, Client
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import Usuario, Producto, Favorito
import json

class IntegrationTests(TestCase):
    def setUp(self):
        """Configuración inicial para las pruebas de integración"""
        
        self.usuario = Usuario.objects.create(
            nombre='Test User',
            usuario='testuser',
            telefono='123456789',
            contraseña_hash='password123'
        )
        
        
        self.producto = Producto.objects.create(
            source='test_source',
            name='Test Product',
            price=99.99,
            vendor='Test Vendor',
            image='http://test.com/image.jpg',
            url='http://test.com/product'
        )
        
        
        self.client = APIClient()

    def test_registro_usuario(self):
        """Test de integración para registro de usuario"""
        registro_data = {
            'nombre': 'New User',
            'usuario': 'newuser',
            'telefono': '555555555',
            'contraseña_hash': 'newpassword'
        }
        response = self.client.post(
            reverse('registro-usuario'),
            registro_data,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['mensaje'], 'Usuario registrado correctamente')

    def test_login_usuario(self):
        """Test de integración para login de usuario"""
        login_data = {
            'username': 'testuser',
            'password': 'password123'
        }
        response = self.client.post(
            reverse('login_usuario'),
            login_data,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['valid'])

    def test_guardar_favorito(self):
        """Test de integración para guardar favorito"""
        favorito_data = {
            'usuario_id': self.usuario.id,
            'url': 'http://test.com/product',
            'source': 'test_source',
            'name': 'Test Product',
            'price': 99.99,
            'vendor': 'Test Vendor',
            'image': 'http://test.com/image.jpg'
        }
        response = self.client.post(
            reverse('guardar_favorito'),
            favorito_data,
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['success'])

    def test_listar_favoritos(self):
        """Test de integración para listar favoritos"""
        
        Favorito.objects.create(
            usuario=self.usuario,
            producto=self.producto
        )
        
       
        response = self.client.get(
            reverse('listar_favoritos', kwargs={'usuario_id': self.usuario.id})
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_eliminar_favorito(self):
        """Test de integración para eliminar favorito"""
        
        favorito = Favorito.objects.create(
            usuario=self.usuario,
            producto=self.producto
        )
        
        response = self.client.delete(
            reverse('eliminar_favorito') + f'?usuario_id={self.usuario.id}&producto_id={self.producto.id}'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data['success'])

    def test_perfil_usuario(self):
        """Test de integración para ver perfil de usuario"""
        response = self.client.get(
            reverse('perfil-usuario', kwargs={'usuario_id': self.usuario.id})
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['usuario'], 'testuser')

    def test_precios_metales(self):
        """Test de integración para obtener precios de metales"""
        response = self.client.get(reverse('precios-metales'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('rates', response.data) 