# Casa José · Montoro — Web (HTML + CSS + JS)

Web estática de 12 páginas, lista para **GitHub Pages** y adaptable a **WordPress**.

## Páginas
`index` · `el-restaurante` · `carta` · `vinos` · `galeria` · `contacto` · `aviso-legal` · `politica-privacidad` · `politica-cookies` · `accesibilidad` · `mapa-web` · `404`

## Ver el resultado en GitHub Pages
1. Sube el repositorio. 2. En **Settings → Pages**, elige *Deploy from a branch* → `main` → `/ (root)`.
3. La web queda en `https://USUARIO.github.io/REPO/`.

## Poner tu dominio (SEO)
Canonicals, Open Graph, sitemap y robots llevan un marcador de dominio. Cuando sepas la URL final:
```bash
python3 tools/build.py https://www.tu-dominio.es
```
Regenera todas las páginas, `sitemap.xml`, `robots.txt` y `wordpress/paginas/`. Para la vista previa de GitHub Pages
con subcarpeta usa `https://USUARIO.github.io/REPO`.

## Qué falta por completar
Busca `COMPLETAR` en los HTML (resaltado en amarillo): horario, datos fiscales del titular (aviso legal y privacidad),
hosting y comprobación de accesibilidad física del local. Elimina el resaltado quitando la clase `pendiente` o editando `tools/build.py`.
También: formulario (ahora abre el correo del usuario; en WordPress usa Contact Form 7) y teléfono de WhatsApp si lo hay.

## Editar el horario
El horario está en `tools/build.py` (lista `HORARIO`) y el aviso «abierto ahora» de la barra superior lo calcula `assets/js/main.js` (objeto `SCH`, en minutos desde las 0:00; pasar de 1440 = pasada la medianoche). Cambia los dos y ejecuta el generador.

## Añadir fotos de platos
Copia la foto optimizada en `assets/img/` (WebP, dos tamaños, p. ej. `plato-xxx-600.webp` y `plato-xxx-1200.webp`) y añade una línea a la lista `PLATOS` de `tools/build.py` (archivo, ancho, alto, anchos, pie y texto alternativo). Aparecen solas en la portada y en la galería.

## Editar la carta
Los platos y precios están en `tools/build.py` (listas `TABERNA`, `NEO`, `VINOS`). Cambia y ejecuta el comando de arriba.

## WordPress
Ver [WORDPRESS.md](WORDPRESS.md).

## Tipografías
Cardo (titulares) y DM Sans (textos), con licencia SIL Open Font License (ver `assets/fonts/OFL-*.txt`). Se sirven desde la propia web, sin Google Fonts, así que no envían datos a terceros.
