# DOCTOR BURGER — Menú digital

Sitio estático responsive hecho con HTML, CSS y JavaScript. Incluye el menú entregado, enlaces directos de WhatsApp e ilustraciones SVG originales de estilo vectorial.

## Probar localmente
Abre `index.html` en un navegador.

## Publicar gratis con GitHub Pages
1. Crea una cuenta gratuita en https://github.com si aún no tienes.
2. Crea un repositorio público llamado `doctor-burger-menu`.
3. Sube todos los archivos y la carpeta `assets` manteniendo la estructura.
4. En el repositorio entra a **Settings → Pages**.
5. En **Build and deployment**, selecciona **Deploy from a branch**.
6. Selecciona la rama `main` y la carpeta `/ (root)`, guarda.
7. GitHub mostrará la URL pública, normalmente `https://TU-USUARIO.github.io/doctor-burger-menu/`.

## Código QR definitivo
No se incluye un QR provisional porque debe apuntar a la URL pública final. Cuando GitHub Pages publique el sitio:
- Copia la URL exacta.
- Abre un generador de QR confiable o crea el QR desde esa URL.
- Descarga en SVG o PNG de alta resolución y prueba el escaneo antes de imprimir.

## Edición
- Productos y precios: `index.html`.
- Diseño: `styles.css`.
- Interacciones: `script.js`.
- Ilustraciones: carpeta `assets` (SVG livianos).

## Notas de fidelidad
Los nombres y precios se han transcrito del texto facilitado. No se inventaron dirección, horario, domicilio ni pagos. Las ilustraciones son representaciones gráficas conceptuales, no fotografías de los platos reales.

## Generar el QR desde la URL publicada (opcional)
Instala `qrcode[pil]` y ejecuta:
`python generar_qr.py https://TU-USUARIO.github.io/doctor-burger-menu/`
El archivo `doctor-burger-qr.png` se guardará en la carpeta actual a 300 DPI.
