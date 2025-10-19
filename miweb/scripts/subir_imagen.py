import os
import sys
import django

# 🔹 Configuración de Django
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Perfumeria/miweb
sys.path.append(BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "miweb.settings")
django.setup()

from home.models import Producto, ImagenProducto
from django.core.files import File

# Carpeta donde están las imágenes originales
IMAGES_ROOT = os.path.join(BASE_DIR, "home", "static", "home")

def normalize_name(name):
    """
    Convierte el nombre del producto a CamelCase, coincidiendo con las carpetas.
    Ejemplo: "Perfume Eau de Parfum" -> "PerfumeEauDeParfum"
    """
    import unicodedata
    import re

    # Eliminar acentos
    name = ''.join(c for c in unicodedata.normalize('NFD', name)
                   if unicodedata.category(c) != 'Mn')
    
    # Quitar caracteres que no sean letras ni números ni espacios
    name = re.sub(r'[^A-Za-z0-9 ]', '', name)
    
    # Convertir a CamelCase
    words = name.split()
    return ''.join(word.capitalize() for word in words)

# 🔹 Limpiar imágenes existentes
print("Eliminando imágenes anteriores...")
ImagenProducto.objects.all().delete()

# 🔹 Iterar sobre todos los productos
productos = Producto.objects.all()
for producto in productos:
    folder_name = normalize_name(producto.nombre)
    folder_path = os.path.join(IMAGES_ROOT, folder_name)

    if not os.path.isdir(folder_path):
        print(f"No existe carpeta para el producto '{producto.nombre}'")
        continue

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            # Crear ruta relativa dentro de MEDIA_ROOT
            relative_path = os.path.join('productos', str(producto.id), filename)
            
            with open(file_path, 'rb') as f:
                ImagenProducto.objects.create(
                    producto=producto,
                    imagen=File(f, name=relative_path)
                )
                print(f"Imagen '{filename}' subida para '{producto.nombre}'")

print("Carga de imágenes finalizada.")
