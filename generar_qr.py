"""Genera un QR imprimible para la URL pública final de Doctor Burger.
Uso: python generar_qr.py https://TU-USUARIO.github.io/doctor-burger-menu/
Instalación: pip install "qrcode[pil]"
"""
import sys
from pathlib import Path
try:
    import qrcode
except ImportError:
    raise SystemExit('Instala primero la dependencia: pip install "qrcode[pil]"')
if len(sys.argv) != 2 or not sys.argv[1].startswith(('https://', 'http://')):
    raise SystemExit('Uso: python generar_qr.py https://tu-url-publica-del-menu/')
url = sys.argv[1]
qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=14, border=5)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color='black', back_color='white').convert('RGB')
output = Path('doctor-burger-qr.png')
img.save(output, dpi=(300, 300))
print(f'QR generado: {output.resolve()}')
