from rest_framework import serializers
from tienda.models import Categoria, Juego, Pedido
from django.db import transaction
from django.db.models import F
from tienda.forms import FormVenta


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


class PedidoSerializer(serializers.ModelSerializer):

    juego = serializers.CharField(
        source='juego.nombre',
        read_only=True
    )

    total = serializers.SerializerMethodField()

    def get_total(self, obj):
        return obj.juego.precio * obj.cantidad

    class Meta:
        model = Pedido
        fields = [
            'id',
            'codigo',
            'juego',
            'nombre_cliente',
            'correo',
            'telefono',
            'cantidad',
            'fecha_pedido',
            'total',
        ]
        read_only_fields = fields


class PedidoCreateSerializer(serializers.Serializer):

    juego = serializers.PrimaryKeyRelatedField(
        queryset=Juego.objects.filter(disponible=True)
    )

    telefono = serializers.CharField(max_length=20)

    cantidad = serializers.IntegerField(
        min_value=1,
        max_value=5
    )

    def validate(self, attrs):
        form = FormVenta(
            data={
                'telefono': attrs['telefono'],
                'cantidad': attrs['cantidad'],
            },
            juego=attrs['juego']
        )

        if not form.is_valid():
            raise serializers.ValidationError(form.errors)

        attrs['cantidad'] = form.cleaned_data['cantidad']
        attrs['telefono'] = form.cleaned_data['telefono']

        return attrs

    def create(self, validated_data):
        request = self.context['request']
        juego = validated_data['juego']
        cantidad = validated_data['cantidad']

        with transaction.atomic():

            stock_actualizado = Juego.objects.filter(
                pk=juego.pk,
                disponible=True,
                stock__gte=cantidad,
            ).update(stock=F('stock') - cantidad)

            if not stock_actualizado:
                juego.refresh_from_db(fields=['stock', 'disponible'])

                if not juego.disponible:
                    raise serializers.ValidationError({
                        'juego': 'Este juego no está disponible.'
                    })

                raise serializers.ValidationError({
                    'cantidad': f'Solo hay {juego.stock} unidades disponibles.'
                })

            return Pedido.objects.create(
                usuario=request.user,
                juego=juego,
                nombre_cliente=request.user.first_name or request.user.username,
                correo=request.user.email,
                telefono=validated_data['telefono'],
                cantidad=cantidad,
            )

class JuegoUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Juego
        fields = ['precio', 'stock', 'disponible']