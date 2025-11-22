from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('usuarios.urls')),
    path('clientes/', include('clientes.urls')),
    path('ventas/', include('ventas.urls')),
    path('facturacion/', include('facturacion.urls')),
    path('nomina/', include('nomina.urls')),
    path('cuentas/', include('cuentas.urls')),
    path('productos/', include('productos.urls')),
    path('inventario/', include('inventario.urls')),
    path('caja/', include('caja.urls')),
    path('pizarra/', include('pizarra.urls')),
    path('documentos/', include('documentos.urls')),
    path('reportes/', include('reportes.urls')),
]