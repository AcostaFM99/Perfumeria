from django.shortcuts import render, redirect, get_object_or_404
from django.conf import settings
from django.http import HttpResponse
import mercadopago
from .forms import RegistroUsuarioForm
from .models import Usuario, Producto,Carrito, ProductoEnOferta, ItemCarrito
from django.urls import reverse
from django.contrib.auth.decorators import login_required


# =========================
# VISTAS PÚBLICAS
# =========================

def index(request):
    productos = Producto.objects.all()
    return render(request, 'home/index.html', {'productos': productos})


def compra_producto_view(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if 'usuario_id' not in request.session:
        return redirect('login')

    # SDK de Mercado Pago
    sdk = mercadopago.SDK(settings.MERCADO_PAGO_ACCESS_TOKEN)

    # URL base de tu app
    dominio_actual = request.get_host()  # ej: '127.0.0.1:8000' o 'tu-dominio.com'
    esquema = 'https' if not settings.DEBUG else 'http'
    
    # URLs de retorno
    back_urls = {
        "success": f"{esquema}://{dominio_actual}{reverse('pago_exitoso')}",
        "failure": f"{esquema}://{dominio_actual}{reverse('pago_fallido')}",
        "pending": f"{esquema}://{dominio_actual}{reverse('pago_pendiente')}"
    }

    # Solo activar auto_return si no estamos en DEBUG (producción)
    auto_return = "approved" if not settings.DEBUG else None

    preference_data = {
        "items": [
            {
                "title": producto.nombre,
                "quantity": 1,
                "currency_id": "ARS",
                "unit_price": float(producto.precio or 0),
            }
        ],
        "back_urls": back_urls,
    }

    if auto_return:
        preference_data["auto_return"] = auto_return

    try:
        preference_response = sdk.preference().create(preference_data)
        response_data = preference_response.get("response")
        preference_id = response_data.get("id") if response_data else None
        if not preference_id:
            return HttpResponse(f"Error generando preferencia: {response_data}")
    except Exception as e:
        return HttpResponse(f"Error al generar la preferencia de pago: {str(e)}")

    context = {
        "producto": producto,
        "preference_id": preference_id,
        "public_key": settings.MERCADO_PAGO_PUBLIC_KEY,
    }
    return render(request, "home/compra_producto.html", context)


# =========================
# OTRAS VISTAS QUE SE MENCIONAN EN urls.py
# =========================

def login_usuario(request):
    error = None

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Intentar obtener el usuario con ese correo y contraseña
        try:
            usuario = Usuario.objects.get(email=email, password=password)
            # Guardar datos en sesión
            request.session['usuario_id'] = usuario.id
            request.session['usuario_email'] = usuario.email
            request.session['usuario_name'] = usuario.name
            request.session['usuario_estatus'] = usuario.estatus
            return redirect('home')
        except Usuario.DoesNotExist:
            error = "Correo o contraseña incorrectos"

    return render(request, 'home/login.html', {'error': error}) 


def logout_view(request):
    request.session.flush()
    return redirect('home')


def registro_usuario(request):
    form = RegistroUsuarioForm()
    return render(request, 'home/registro.html', {'form': form})


def admin_view(request):
    return render(request, 'home/admin.html')


# DASHBOARD
def dashboard(request):
    if request.session.get('usuario_estatus') != 'admin':
        return redirect('home')

    # Obtener filtros desde GET
    nombre = request.GET.get('nombre', '')
    marca = request.GET.get('marca', '')
    modelo = request.GET.get('modelo', '')
    precio = request.GET.get('precio', '')
    ver_todos = request.GET.get('ver_todos', '')

    # Lista de productos filtrada según los parámetros
    productos = Producto.objects.all()
    if nombre:
        productos = productos.filter(nombre=nombre)
    if marca:
        productos = productos.filter(marca=marca)
    if modelo:
        productos = productos.filter(modelo=modelo)
    if precio:
        productos = productos.filter(precio=precio)

    # Si no se clickeó "Ver todos", no mostrar productos
    if not ver_todos and not any([nombre, marca, modelo, precio]):
        productos = []

    # Valores únicos para los selects
    nombres = Producto.objects.values_list('nombre', flat=True).distinct()
    marcas = Producto.objects.values_list('marca', flat=True).distinct()
    modelos = Producto.objects.values_list('modelo', flat=True).distinct()
    precios = Producto.objects.values_list('precio', flat=True).distinct()

    usuarios = Usuario.objects.all()

    context = {
        'user_name': request.session.get('usuario_name', 'Admin'),
        'productos': productos,
        'usuarios': usuarios,
        'nombres': nombres,
        'marcas': marcas,
        'modelos': modelos,
        'precios': precios,
        'filtros': {
            'nombre': nombre,
            'marca': marca,
            'modelo': modelo,
            'precio': precio,
        }
    }
    return render(request, 'home/dashboard.html', context)

# AGREGAR USUARIO

def registro_usuario(request):
    error = None

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        telefono = request.POST.get("telefono")
        direccion = request.POST.get("direccion")
        numero = request.POST.get("numero")
        localidad = request.POST.get("localidad")

        # Verificar si el email ya existe
        if Usuario.objects.filter(email=email).exists():
            error = "El correo ya está registrado"
        else:
            # Crear usuario
            usuario = Usuario.objects.create(
                name=name,
                email=email,
                password=password,
                telefono=telefono,
                direccion=direccion,
                numero=numero,
                Localidad=localidad
            )

            # Guardar datos en sesión (loguear automáticamente)
            request.session['usuario_id'] = usuario.id
            request.session['usuario_name'] = usuario.name
            request.session['usuario_email'] = usuario.email
            request.session['usuario_estatus'] = usuario.estatus

            return redirect('home')  # Redirige al index.html

    return render(request, 'home/registro.html', {'error': error})



def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    usuario = get_object_or_404(Usuario, id=request.session["usuario_id"])

    # Obtener o crear el carrito del usuario
    carrito, _ = Carrito.objects.get_or_create(usuario=usuario)

    # Buscar si el producto ya está en el carrito
    item, creado = ItemCarrito.objects.get_or_create(carrito=carrito, producto=producto)
    if not creado:
        item.cantidad += 1
        item.save()

    return redirect("ver_carrito")


@login_required
def ver_carrito(request):
    usuario = get_object_or_404(Usuario, id=request.session["usuario_id"])
    carrito, _ = Carrito.objects.get_or_create(usuario=usuario)
    items = carrito.items.select_related("producto")
    total = carrito.total()

    return render(request, "home/carrito.html", {"carrito": carrito, "items": items, "total": total})


@login_required
def eliminar_del_carrito(request, item_id):
    item = get_object_or_404(ItemCarrito, id=item_id)
    item.delete()
    return redirect("ver_carrito")


@login_required
def actualizar_cantidad(request, item_id):
    item = get_object_or_404(ItemCarrito, id=item_id)
    if request.method == "POST":
        nueva_cantidad = int(request.POST.get("cantidad", 1))
        if nueva_cantidad > 0:
            item.cantidad = nueva_cantidad
            item.save()
    return redirect("ver_carrito")
def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    usuario = get_object_or_404(Usuario, id=request.session["usuario_id"])

    # Obtener o crear el carrito del usuario
    carrito, _ = Carrito.objects.get_or_create(usuario=usuario)

    # Buscar si el producto ya está en el carrito
    item, creado = ItemCarrito.objects.get_or_create(carrito=carrito, producto=producto)
    if not creado:
        item.cantidad += 1
        item.save()

    return redirect("ver_carrito")



@login_required
def ver_carrito(request):
    usuario = get_object_or_404(Usuario, id=request.session["usuario_id"])
    carrito, _ = Carrito.objects.get_or_create(usuario=usuario)
    items = carrito.items.select_related("producto")
    total = carrito.total()

    return render(request, "home/carrito.html", {"carrito": carrito, "items": items, "total": total})


@login_required
def eliminar_del_carrito(request, item_id):
    item = get_object_or_404(ItemCarrito, id=item_id)
    item.delete()
    return redirect("ver_carrito")


@login_required
def actualizar_cantidad(request, item_id):
    item = get_object_or_404(ItemCarrito, id=item_id)
    if request.method == "POST":
        nueva_cantidad = int(request.POST.get("cantidad", 1))
        if nueva_cantidad > 0:
            item.cantidad = nueva_cantidad
            item.save()
    return redirect("ver_carrito")







# AGREGAR PRODUCTO
def dashboard_agregar_producto(request):
    if request.method == "POST":
        nombre = request.POST.get('nombre')
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo', '')
        precio = request.POST.get('precio')
        imagen = request.FILES.get('imagen')

        Producto.objects.create(
            nombre=nombre,
            marca=marca,
            modelo=modelo,
            precio=precio,
            imagen=imagen
        )
    return redirect('dashboard')

# MODIFICAR PRODUCTO
def dashboard_modificar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == "POST":
        producto.nombre = request.POST.get('nombre')
        producto.marca = request.POST.get('marca')
        producto.modelo = request.POST.get('modelo', '')
        producto.precio = request.POST.get('precio')
        if request.FILES.get('imagen'):
            producto.imagen = request.FILES.get('imagen')
        producto.save()
        return redirect('dashboard')

    return render(request, 'home/dashboard_modificar.html', {
        'producto': producto
    })

# ELIMINAR PRODUCTO
def dashboard_eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect('dashboard')


def dashboard_eliminar_usuario(request, usuario_id):
    # Solo permitir admins
    if not request.session.get('usuario_id'):
        return redirect('login')
    
    usuario = get_object_or_404(Usuario, id=usuario_id)
    
    # Evitar que el admin se borre a sí mismo
    if usuario.id == request.session['usuario_id']:
        return redirect('dashboard')
    
    usuario.delete()
    return redirect('dashboard')


def ofertas_view(request):
    productos_oferta = ProductoEnOferta.objects.all()
    return render(request, 'home/ofertas.html', {'productos': productos_oferta})


def pago_exitoso(request):
    return render(request, 'home/pago_exitoso.html')


def pago_fallido(request):
    return render(request, 'home/pago_fallido.html')


def pago_pendiente(request):
    return render(request, 'home/pago_pendiente.html')
