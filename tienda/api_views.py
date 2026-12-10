from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny

from tienda.models import Categoria, Juego
from tienda.serializers import CategoriaSerializer, JuegoSerializer


class CategoriaListAPIView(ListAPIView):
    queryset = Categoria.objects.all().order_by('nombre')
    serializer_class = CategoriaSerializer
    permission_classes = [AllowAny]


class JuegoListAPIView(ListAPIView):
    queryset = Juego.objects.filter(
        disponible=True
    ).select_related('categoria').order_by('nombre')

    serializer_class = JuegoSerializer
    permission_classes = [AllowAny]


class JuegoDetailAPIView(RetrieveAPIView):
    queryset = Juego.objects.filter(
        disponible=True
    ).select_related('categoria')

    serializer_class = JuegoSerializer
    permission_classes = [AllowAny]