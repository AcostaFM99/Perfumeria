from django.db import models



class Carrito(models.Model):
    usuario = models.ForeignKey('home.Usuario', on_delete=models.CASCADE, related_name='carrito')

    def total(self):
        return sum(item.subtotal() for item in self.items.all())

    def __str__(self):
        return f"Carrito de {self.usuario.nombre}"


class ItemCarrito(models.Model):
    carrito = models.ForeignKey(Carrito, on_delete=models.CASCADE, related_name='items')
    producto = models.ForeignKey('home.Producto', on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.cantidad * self.producto.precio

    def __str__(self):
        return f"{self.cantidad} × {self.producto.nombre}"

class Usuario(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=255)
    numero = models.CharField(max_length=255, default='0')  # default agregado
    Localidad = models.CharField(max_length=255, default='Desconocida')  # default agregado
    estatus = models.CharField(max_length=50, default='user')

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.name


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50, blank=True)
    descripcion = models.TextField()
    cantidad = models.PositiveIntegerField(default=0)
    valor_compra = models.DecimalField(max_digits=10, decimal_places=2)  # costo
    precio = models.DecimalField(max_digits=10, decimal_places=2)  # precio de venta
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    imagen_principal = models.ImageField(upload_to='productos/', null=True, blank=True)


    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "productos"

    def __str__(self):
        return f"{self.nombre} - {self.marca} ({self.modelo})"


class ProductoEnOferta(models.Model):
    producto = models.OneToOneField(Producto, on_delete=models.CASCADE)
    precio_oferta = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_inicio = models.DateField(auto_now_add=True)
    fecha_fin = models.DateField(blank=True, null=True)

    class Meta:
        db_table = "productos_en_oferta"

    def __str__(self):
        return f"{self.producto.nombre} - Oferta"
    

    
def ruta_producto(instance, filename):
    # Guardará en MEDIA_ROOT/productos/<producto_id>/<nombre_archivo>
    return f"productos/{instance.producto.id}/{filename}"


# ===========================
# Modelo para varias imágenes por producto
# ===========================
class ImagenProducto(models.Model):
    producto = models.ForeignKey(Producto, related_name='imagenes', on_delete=models.CASCADE)
    imagen = models.ImageField(upload_to=ruta_producto)

    class Meta:
        db_table = "imagenes_producto"

    def __str__(self):
        return f"Imagen de {self.producto.nombre}"