#!/usr/bin/env python3
"""
Script para generar texturas de neón para el mod Neon Signs
Requiere: pip install Pillow
"""

from PIL import Image, ImageDraw, ImageFilter
import os

def create_textures_folder():
    """Crea la carpeta de texturas si no existe"""
    if not os.path.exists('textures'):
        os.makedirs('textures')
        print("✓ Carpeta 'textures' creada")

def create_neon_sign_texture(color_name, rgb, size=64):
    """
    Crea texturas para un cartel de neón de un color específico
    
    Args:
        color_name: Nombre del color (ej: 'blue', 'red')
        rgb: Tupla RGB del color (ej: (0, 191, 255))
        size: Tamaño de la textura en píxeles (default: 64)
    """
    
    # === TEXTURA FRONTAL (cara visible con neón) ===
    img = Image.new('RGBA', (size, size), (10, 10, 10, 255))
    draw = ImageDraw.Draw(img)
    
    # Dibujar múltiples bordes de neón con efecto de glow
    border_layers = 6
    for i in range(border_layers):
        # Calcular alpha decreciente para efecto de brillo
        alpha = int(255 * (1 - (i / border_layers) ** 0.5))
        color_with_alpha = rgb + (alpha,)
        
        # Dibujar rectángulo de borde
        offset = i
        draw.rectangle(
            [offset, offset, size-1-offset, size-1-offset],
            outline=color_with_alpha,
            width=1
        )
    
    # Aplicar blur gaussiano para suavizar el efecto glow
    img = img.filter(ImageFilter.GaussianBlur(radius=2))
    
    # Añadir brillo extra en el centro del borde
    draw = ImageDraw.Draw(img)
    border_width = 3
    for i in range(border_width):
        alpha = int(200 - i * 50)
        color_with_alpha = rgb + (alpha,)
        draw.rectangle(
            [i, i, size-1-i, size-1-i],
            outline=color_with_alpha,
            width=1
        )
    
    # Guardar textura frontal
    img.save(f'textures/neon_sign_{color_name}_front.png')
    
    # === TEXTURAS LATERALES Y SUPERIOR/INFERIOR ===
    # Versión más oscura para los lados
    side_img = Image.new('RGBA', (size, size), (15, 15, 15, 255))
    side_draw = ImageDraw.Draw(side_img)
    
    # Borde de neón más tenue en los lados
    for i in range(3):
        alpha = int(150 - i * 40)
        color_with_alpha = rgb + (alpha,)
        side_draw.rectangle(
            [i, i, size-1-i, size-1-i],
            outline=color_with_alpha,
            width=1
        )
    
    side_img = side_img.filter(ImageFilter.GaussianBlur(radius=1))
    side_img.save(f'textures/neon_sign_{color_name}_side.png')
    side_img.save(f'textures/neon_sign_{color_name}_top.png')
    side_img.save(f'textures/neon_sign_{color_name}_bottom.png')
    
    # === TEXTURA TRASERA (parte que toca la pared) ===
    back_img = Image.new('RGBA', (size, size), (5, 5, 5, 255))
    back_draw = ImageDraw.Draw(back_img)
    
    # Añadir algo de detalle a la parte trasera
    for i in range(2, size-2, 8):
        back_draw.line([(i, 2), (i, size-3)], fill=(20, 20, 20, 255), width=1)
        back_draw.line([(2, i), (size-3, i)], fill=(20, 20, 20, 255), width=1)
    
    back_img.save(f'textures/neon_sign_{color_name}_back.png')
    
    # === TEXTURA DE INVENTARIO (16x16 para el icono) ===
    inv_img = img.resize((16, 16), Image.Resampling.LANCZOS)
    inv_img.save(f'textures/neon_sign_{color_name}_inv.png')
    
    print(f'✓ Texturas de cartel creadas: neon_sign_{color_name}_*.png')


def create_neon_frame_texture(color_name, rgb, size=64):
    """
    Crea texturas para un marco de neón (vacío, solo bordes)
    
    Args:
        color_name: Nombre del color
        rgb: Tupla RGB del color
        size: Tamaño de la textura
    """
    
    # === TEXTURA FRONTAL DEL MARCO ===
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))  # Fondo transparente
    draw = ImageDraw.Draw(img)
    
    frame_width = 6  # Ancho del marco en píxeles
    
    # Dibujar cada borde del marco con efecto glow
    for i in range(frame_width):
        alpha = int(255 * (1 - i / frame_width))
        color_with_alpha = rgb + (alpha,)
        
        # Borde superior
        draw.rectangle([0, i, size, i+1], fill=color_with_alpha)
        # Borde inferior
        draw.rectangle([0, size-1-i, size, size-i], fill=color_with_alpha)
        # Borde izquierdo
        draw.rectangle([i, 0, i+1, size], fill=color_with_alpha)
        # Borde derecho
        draw.rectangle([size-1-i, 0, size-i, size], fill=color_with_alpha)
    
    # Aplicar blur para efecto glow
    img = img.filter(ImageFilter.GaussianBlur(radius=2))
    
    # Añadir brillo intenso en los bordes
    draw = ImageDraw.Draw(img)
    for i in range(3):
        alpha = int(255 - i * 60)
        color_with_alpha = rgb + (alpha,)
        
        # Líneas brillantes en los bordes
        draw.rectangle([i, i, size-1-i, i+1], fill=color_with_alpha)
        draw.rectangle([i, size-2-i, size-1-i, size-1-i], fill=color_with_alpha)
        draw.rectangle([i, i, i+1, size-1-i], fill=color_with_alpha)
        draw.rectangle([size-2-i, i, size-1-i, size-1-i], fill=color_with_alpha)
    
    img.save(f'textures/neon_frame_{color_name}_front.png')
    
    # === TEXTURA DE BORDES (edge) ===
    edge_img = Image.new('RGBA', (size, size), (10, 10, 10, 255))
    edge_draw = ImageDraw.Draw(edge_img)
    
    # Borde de neón en los edges
    for i in range(4):
        alpha = int(180 - i * 40)
        color_with_alpha = rgb + (alpha,)
        edge_draw.rectangle(
            [i, i, size-1-i, size-1-i],
            outline=color_with_alpha,
            width=1
        )
    
    edge_img = edge_img.filter(ImageFilter.GaussianBlur(radius=1))
    edge_img.save(f'textures/neon_frame_{color_name}_edge.png')
    
    # === TEXTURA TRASERA ===
    back_img = Image.new('RGBA', (size, size), (8, 8, 8, 255))
    back_img.save(f'textures/neon_frame_{color_name}_back.png')
    
    # === INVENTARIO ===
    inv_img = img.resize((16, 16), Image.Resampling.LANCZOS)
    inv_img.save(f'textures/neon_frame_{color_name}_inv.png')
    
    print(f'✓ Texturas de marco creadas: neon_frame_{color_name}_*.png')


def main():
    """Función principal"""
    print("=" * 50)
    print("Generador de Texturas - Neon Signs Mod")
    print("=" * 50)
    print()
    
    # Crear carpeta de texturas
    create_textures_folder()
    print()
    
    # Definir todos los colores
    colors = {
        'blue': (0, 191, 255),
        'yellow': (255, 255, 0),
        'red': (255, 0, 0),
        'orange': (255, 140, 0),
        'brown': (139, 69, 19),
        'pink': (255, 182, 193),
        'magenta': (255, 0, 255),
        'violet': (139, 0, 255),
        'green': (0, 255, 0),
        'grey': (128, 128, 128),
        'white': (255, 255, 255),
        'black': (40, 40, 40),  # Más claro para visibilidad
        'cyan': (0, 255, 255),
    }
    
    print(f"Generando texturas para {len(colors)} colores...")
    print()
    
    # Generar texturas para cada color
    for color_name, rgb in colors.items():
        print(f"Procesando color: {color_name.upper()}")
        create_neon_sign_texture(color_name, rgb)
        create_neon_frame_texture(color_name, rgb)
        print()
    
    print("=" * 50)
    print("✓ ¡TODAS LAS TEXTURAS GENERADAS EXITOSAMENTE!")
    print("=" * 50)
    print()
    print(f"Total de archivos creados: {len(colors) * 10}")
    print("Ubicación: ./textures/")
    print()
    print("Próximos pasos:")
    print("1. Revisa las texturas en la carpeta 'textures/'")
    print("2. Edítalas en GIMP/Photoshop si quieres mejorarlas")
    print("3. Copia el mod completo a tu carpeta de mods de Luanti")
    print("4. ¡Disfruta tus carteles de neón!")
    print()


if __name__ == "__main__":
    try:
        main()
    except ImportError:
        print("ERROR: PIL/Pillow no está instalado")
        print("Instala con: pip install Pillow")
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()