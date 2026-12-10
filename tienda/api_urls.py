from django.urls import path

from tienda.api_views import (
    CategoriaListAPIView,
    JuegoListAPIView,
    JuegoDetailAPIView,
)

urlpatterns = [
    path('categorias/', CategoriaListAPIView.as_view(), name='api_categorias'),
    path('juegos/', JuegoListAPIView.as_view(), name='api_juegos'),
    path('juegos/<int:pk>/', JuegoDetailAPIView.as_view(), name='api_juego_detalle'),
]