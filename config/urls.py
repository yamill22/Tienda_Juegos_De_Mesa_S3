
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from tienda import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.catalogo, name='catalogo'),
    path('registro/', views.registro, name='registro'),
    path('detalle/<int:juego_id>/', views.detalle_juego, name='detalle'),
    path('comprobante/<str:codigo>/', views.comprobante_pedido, name='comprobante')
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
