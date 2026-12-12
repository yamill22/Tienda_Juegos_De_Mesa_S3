from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveAPIView, RetrieveUpdateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser

from tienda.models import Categoria, Juego, Pedido
from tienda.serializers import CategoriaSerializer, JuegoSerializer, PedidoSerializer, PedidoCreateSerializer, JuegoUpdateSerializer


class CategoriaListAPIView(ListAPIView):
    queryset = Categoria.objects.all().order_by('nombre')
    serializer_class = CategoriaSerializer
    permission_classes = [AllowAny]


class JuegoListAPIView(ListAPIView):
    serializer_class = JuegoSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Juego.objects.filter(
            disponible=True
        ).select_related('categoria').order_by('nombre')

        categoria = self.request.query_params.get('categoria')
        buscar = self.request.query_params.get('buscar', '').strip()

        if categoria:
            if categoria.isdigit():
                queryset = queryset.filter(categoria_id=int(categoria))
            else:
                return queryset.none()

        if buscar:
            queryset = queryset.filter(nombre__icontains=buscar)

        return queryset


class JuegoDetailAPIView(RetrieveUpdateAPIView):
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_permissions(self):
        if self.request.method == 'PATCH':
            return [IsAdminUser()]

        return [AllowAny()]

    def get_queryset(self):
        queryset = Juego.objects.select_related('categoria')

        if self.request.user.is_authenticated and self.request.user.is_staff:
            return queryset

        return queryset.filter(disponible=True)

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return JuegoUpdateSerializer

        return JuegoSerializer



class PedidoListAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pedido.objects.filter(
            usuario=self.request.user
        ).select_related('juego').order_by('-fecha_pedido')

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PedidoCreateSerializer

        return PedidoSerializer




class PedidoDetailAPIView(RetrieveAPIView):
    serializer_class = PedidoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pedido.objects.filter(
            usuario=self.request.user
        ).select_related('juego')