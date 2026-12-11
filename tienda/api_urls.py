from django.urls import path

from tienda.api_views import (
    CategoriaListAPIView,
    JuegoListAPIView,
    JuegoDetailAPIView,
    PedidoListAPIView,
    PedidoDetailAPIView,
)

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [

    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('categorias/', CategoriaListAPIView.as_view(), name='api_categorias'),
    path('juegos/', JuegoListAPIView.as_view(), name='api_juegos'),
    path('juegos/<int:pk>/', JuegoDetailAPIView.as_view(), name='api_juego_detalle'),
    path('pedidos/', PedidoListAPIView.as_view(), name='api_pedidos'),
    path('pedidos/<int:pk>/', PedidoDetailAPIView.as_view(), name='api_pedido_detalle'),
]