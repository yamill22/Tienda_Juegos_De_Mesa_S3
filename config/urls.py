
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve
from tienda import views
from django.contrib.auth import views as auth_views
from tienda.forms import FormInicioSesion

urlpatterns = [
    path('admin/', admin.site.urls),
    path('registro/', views.registro, name='registro'),
    path('ingresar/', auth_views.LoginView.as_view(template_name='login.html', authentication_form=FormInicioSesion), name='login'),
    path('salir/', auth_views.LogoutView.as_view(next_page='catalogo'), name='logout'),
    path('detalle/<int:juego_id>/', views.detalle_juego, name='detalle'),
    path('comprobante/<str:codigo>/', views.comprobante_pedido, name='comprobante'),
    path('mis-pedidos/', views.mis_pedidos, name='mis_pedidos'),
    path('api/', include('tienda.api_urls')),
    path('', views.catalogo, name='catalogo'),

]

urlpatterns += [
    re_path(r'^media/(?P<path>.*)$', serve, {
        'document_root': settings.MEDIA_ROOT
    }),
]
