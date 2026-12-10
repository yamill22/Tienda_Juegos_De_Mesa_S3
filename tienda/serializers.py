from rest_framework import serializers
from tienda.models import Categoria, Juego


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class JuegoSerializer(serializers.ModelSerializer):

    categoria = serializers.CharField(
        source='categoria.nombre',
        read_only=True
    )

    agotado = serializers.SerializerMethodField()

    imagen = serializers.SerializerMethodField()

    def get_agotado(self, obj):
        return obj.stock == 0

    def get_imagen(self, obj):
        if not obj.imagen:
            return None

        request = self.context.get('request')
        url = obj.imagen.url

        if request:
            return request.build_absolute_uri(url)

        return url

    class Meta:
        model = Juego
        fields = [
            'id',
            'nombre',
            'categoria',
            'precio',
            'jugadores',
            'edad_minima',
            'stock',
            'agotado',
            'imagen',
        ]