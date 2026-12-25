import calendar
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont

# Resolución exacta de tu Kindle 10.ª gen (KT4)
WIDTH, HEIGHT = 600, 800
TIMEZONE = ZoneInfo("America/Mexico_City")

def cargar_fuente(ruta, tamano):
    try:
        return ImageFont.truetype(ruta, tamano)
    except Exception:
        return ImageFont.load_default()

def generar_imagen(output_path="calendario.png"):
    img = Image.new("L", (WIDTH, HEIGHT), 255)  # Fondo blanco
    draw = ImageDraw.Draw(img)

    # Fuentes estándar disponibles en Ubuntu (GitHub Actions)
    f_bold = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    f_reg = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

    font_dia_sem = cargar_fuente(f_bold, 38)
    font_numero = cargar_fuente(f_bold, 130)
    font_mes_anio = cargar_fuente(f_reg, 30)
    font_cabecera = cargar_fuente(f_bold, 24)
    font_cal = cargar_fuente(f_reg, 28)
    font_cal_bold = cargar_fuente(f_bold, 28)

    hoy = datetime.now(TIMEZONE).date()
    dias_semana = ["LUNES", "MARTES", "MIÉRCOLES", "JUEVES", "VIERNES", "SÁBADO", "DOMINGO"]
    meses = ["", "ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO",
             "JULIO", "AGOSTO", "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE"]
    iniciales = ["L", "M", "M", "J", "V", "S", "D"]

    # --- 1. FECHA EN GRANDOTE (Parte superior) ---
    draw.text((WIDTH // 2, 75), dias_semana[hoy.weekday()], fill=0, font=font_dia_sem, anchor="mm")
    draw.text((WIDTH // 2, 180), str(hoy.day), fill=0, font=font_numero, anchor="mm")
    draw.text((WIDTH // 2, 275), f"{meses[hoy.month]} {hoy.year}", fill=60, font=font_mes_anio, anchor="mm")

    # Línea divisoria
    draw.line([(40, 325), (WIDTH - 40, 325)], fill=0, width=3)

    # --- 2. CALENDARIO DEL MES (Parte inferior en grande) ---
    cal = calendar.monthcalendar(hoy.year, hoy.month)
    col_w = (WIDTH - 60) // 7
    start_y = 375

    # Iniciales de los días
    for i, d in enumerate(iniciales):
        x = 30 + i * col_w + col_w // 2
        draw.text((x, start_y), d, fill=80, font=font_cabecera, anchor="mm")

    # Días del mes (espaciado amplio)
    row_h = 68 if len(cal) <= 5 else 58
    for r, semana in enumerate(cal):
        y = start_y + 55 + r * row_h
        for c, dia in enumerate(semana):
            if dia == 0:
                continue
            x = 30 + c * col_w + col_w // 2

            if dia == hoy.day:
                # Hoy: círculo negro con número blanco
                draw.ellipse([x - 26, y - 26, x + 26, y + 26], fill=0)
                draw.text((x, y), str(dia), fill=255, font=font_cal_bold, anchor="mm")
            elif dia < hoy.day:
                # Días pasados: gris tenue y tachados
                draw.text((x, y), str(dia), fill=150, font=font_cal, anchor="mm")
                draw.line([(x - 18, y - 14), (x + 18, y + 14)], fill=80, width=3)
            else:
                # Días futuros
                draw.text((x, y), str(dia), fill=0, font=font_cal, anchor="mm")

    img.save(output_path)
    print(f"Imagen generada: {output_path} ({hoy.day} de {meses[hoy.month]} {hoy.year})")

if __name__ == "__main__":
    generar_imagen()
