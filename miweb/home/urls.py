from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path('', views.index, name='home'),
    path('login/', views.login_usuario, name='login'),
    path('admin/', views.admin_view, name='admin'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('compra/<int:producto_id>/', views.compra_producto_view, name='compra_producto'),
    path('ofertas/', views.ofertas_view, name='ofertas'),
    path('pago_exitoso/', views.pago_exitoso, name='pago_exitoso'),
    path('pago_fallido/', views.pago_fallido, name='pago_fallido'),
    path('pago_pendiente/', views.pago_pendiente, name='pago_pendiente'),
    path('registro/', views.registro_usuario, name='registro'),
    path('dashboard/agregar-producto/', views.dashboard_agregar_producto, name='dashboard_agregar_producto'),
    path('dashboard/modificar-producto/<int:id>/', views.dashboard_modificar_producto, name='dashboard_modificar_producto'),
    path('dashboard/eliminar-producto/<int:id>/', views.dashboard_eliminar_producto, name='dashboard_eliminar_producto'),
    path('dashboard/eliminar-usuario/<int:usuario_id>/', views.dashboard_eliminar_usuario, name='dashboard_eliminar_usuario'),
    path("carrito/", views.ver_carrito, name="ver_carrito"),
    path("carrito/agregar/<int:producto_id>/", views.agregar_al_carrito, name="agregar_al_carrito"),
    path("carrito/eliminar/<int:item_id>/", views.eliminar_del_carrito, name="eliminar_del_carrito"),
    path("carrito/actualizar/<int:item_id>/", views.actualizar_cantidad, name="actualizar_cantidad"),
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
