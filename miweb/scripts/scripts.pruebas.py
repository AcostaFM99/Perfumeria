import os
import sys
import django

# --- Configuración de Django ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Ajusta según la ubicación de scripts/
sys.path.append(BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'miweb.settings')
django.setup()

# --- Importar modelos ---
from home.models import Producto

# --- Lista de productos a agregar ---
productos = [
    {"nombre": "Perfume Eau de Parfum", "marca": "Chanel", "modelo": "C-001", "descripcion": "Aroma floral y elegante", "cantidad": 20, "valor_compra": 1500.00, "precio": 2500.00},
    {"nombre": "Perfume Eau de Toilette", "marca": "Dior", "modelo": "D-101", "descripcion": "Fresco y moderno", "cantidad": 15, "valor_compra": 1200.00, "precio": 2200.00},
    {"nombre": "Crema Corporal Hidratante", "marca": "Nivea", "modelo": "N-201", "descripcion": "Hidratación intensa para todo el cuerpo", "cantidad": 30, "valor_compra": 400.00, "precio": 750.00},
    {"nombre": "Jabón Líquido Aromático", "marca": "Dove", "modelo": "D-301", "descripcion": "Limpieza suave y aroma agradable", "cantidad": 50, "valor_compra": 150.00, "precio": 300.00},
    {"nombre": "Labial Líquido Matte", "marca": "Maybelline", "modelo": "M-401", "descripcion": "Color intenso y duración prolongada", "cantidad": 40, "valor_compra": 200.00, "precio": 450.00},
    {"nombre": "Base Líquida Cover", "marca": "Revlon", "modelo": "R-501", "descripcion": "Cobertura perfecta y acabado natural", "cantidad": 25, "valor_compra": 300.00, "precio": 600.00},
    {"nombre": "Máscara de Pestañas Volumen", "marca": "L'Oréal", "modelo": "L-601", "descripcion": "Pestañas más largas y voluminosas", "cantidad": 35, "valor_compra": 250.00, "precio": 500.00},
    {"nombre": "Sombras de Ojos", "marca": "NYX", "modelo": "N-701", "descripcion": "Paleta de colores vibrantes", "cantidad": 30, "valor_compra": 350.00, "precio": 700.00},
    {"nombre": "Colonia Fresca Unisex", "marca": "Clinique", "modelo": "C-801", "descripcion": "Aroma refrescante y duradero", "cantidad": 20, "valor_compra": 900.00, "precio": 1700.00},
    {"nombre": "Gel de Ducha Energizante", "marca": "Rituals", "modelo": "R-901", "descripcion": "Revitaliza tu piel cada mañana", "cantidad": 40, "valor_compra": 350.00, "precio": 650.00},
    {"nombre": "Perfume Floral Premium", "marca": "Chanel", "modelo": "C-002", "descripcion": "Notas elegantes de rosas y jazmín", "cantidad": 18, "valor_compra": 1800.00, "precio": 3200.00},
    {"nombre": "Perfume Masculino Intenso", "marca": "Dior", "modelo": "D-102", "descripcion": "Aroma fresco y amaderado", "cantidad": 22, "valor_compra": 1600.00, "precio": 2900.00},
    {"nombre": "Crema Facial Antiarrugas", "marca": "Nivea", "modelo": "N-202", "descripcion": "Reafirma y suaviza la piel", "cantidad": 28, "valor_compra": 500.00, "precio": 900.00},
    {"nombre": "Jabón Exfoliante", "marca": "Dove", "modelo": "D-302", "descripcion": "Elimina células muertas y suaviza la piel", "cantidad": 45, "valor_compra": 180.00, "precio": 350.00},
    {"nombre": "Labial Brillante", "marca": "Maybelline", "modelo": "M-402", "descripcion": "Brillo intenso y color duradero", "cantidad": 38, "valor_compra": 220.00, "precio": 480.00},
    {"nombre": "Polvo Compacto", "marca": "Revlon", "modelo": "R-502", "descripcion": "Acabado mate y uniforme", "cantidad": 27, "valor_compra": 250.00, "precio": 500.00},
    {"nombre": "Delineador de Ojos", "marca": "L'Oréal", "modelo": "L-602", "descripcion": "Precisión y color intenso", "cantidad": 33, "valor_compra": 180.00, "precio": 400.00},
    {"nombre": "Paleta de Sombras Profesional", "marca": "NYX", "modelo": "N-702", "descripcion": "Colores para cualquier ocasión", "cantidad": 25, "valor_compra": 400.00, "precio": 750.00},
    {"nombre": "Colonia Femenina Suave", "marca": "Clinique", "modelo": "C-802", "descripcion": "Notas dulces y delicadas", "cantidad": 21, "valor_compra": 950.00, "precio": 1800.00},
    {"nombre": "Gel de Ducha Relajante", "marca": "Rituals", "modelo": "R-902", "descripcion": "Aroma calmante y textura suave", "cantidad": 42, "valor_compra": 360.00, "precio": 680.00},
    {"nombre": "Perfume Clásico Floral", "marca": "Chanel", "modelo": "C-003", "descripcion": "Elegancia en cada nota", "cantidad": 16, "valor_compra": 1900.00, "precio": 3400.00},
    {"nombre": "Perfume Citrus Masculino", "marca": "Dior", "modelo": "D-103", "descripcion": "Aroma fresco y cítrico", "cantidad": 19, "valor_compra": 1500.00, "precio": 2800.00},
    {"nombre": "Crema Hidratante Corporal", "marca": "Nivea", "modelo": "N-203", "descripcion": "Suaviza y nutre la piel", "cantidad": 35, "valor_compra": 450.00, "precio": 800.00},
    {"nombre": "Jabón de Manos Suave", "marca": "Dove", "modelo": "D-303", "descripcion": "Cuidado diario de las manos", "cantidad": 50, "valor_compra": 120.00, "precio": 250.00},
    {"nombre": "Labial Hidratante", "marca": "Maybelline", "modelo": "M-403", "descripcion": "Color natural y labios suaves", "cantidad": 36, "valor_compra": 210.00, "precio": 450.00},
    {"nombre": "Base Compacta", "marca": "Revlon", "modelo": "R-503", "descripcion": "Cobertura ligera y uniforme", "cantidad": 29, "valor_compra": 280.00, "precio": 550.00},
    {"nombre": "Máscara de Pestañas Waterproof", "marca": "L'Oréal", "modelo": "L-603", "descripcion": "Duración y volumen todo el día", "cantidad": 32, "valor_compra": 260.00, "precio": 520.00},
    {"nombre": "Paleta de Sombras Mini", "marca": "NYX", "modelo": "N-703", "descripcion": "Colores básicos y fáciles de usar", "cantidad": 28, "valor_compra": 300.00, "precio": 600.00},
    {"nombre": "Colonia Unisex Refrescante", "marca": "Clinique", "modelo": "C-803", "descripcion": "Ideal para uso diario", "cantidad": 23, "valor_compra": 900.00, "precio": 1700.00},
]

# Crear productos en la base de datos
for p in productos:
    producto = Producto.objects.create(
        nombre=p["nombre"],
        marca=p["marca"],
        modelo=p["modelo"],
        descripcion=p["descripcion"],
        cantidad=p["cantidad"],
        valor_compra=p["valor_compra"],
        precio=p["precio"],
        imagen=None  # Podés agregar imágenes si querés
    )
    print(f"Producto creado: {producto.nombre} - {producto.marca} - ${producto.precio}")

print("¡30 productos creados correctamente!")