# Pasar la web a WordPress

Todo lo de esta carpeta ya está preparado con rutas de WordPress: enlaces del tipo `/carta/` y recursos en
`/wp-content/uploads/casa-jose/assets/...`. Si prefieres otra carpeta, ejecuta
`python3 tools/build.py https://tu-dominio.es /otra/ruta/` y se regenera todo.

## 1. Subir los recursos
Copia la carpeta `assets/` completa a `wp-content/uploads/casa-jose/` (FTP o gestor de archivos del hosting).

## 2. Crear las páginas
En **Páginas → Añadir nueva**, crea una por cada archivo de `wordpress/paginas/` con estos enlaces permanentes
(slug): `inicio` (portada fija), `el-restaurante`, `carta`, `vinos`, `galeria`, `contacto`, `aviso-legal`,
`politica-privacidad`, `politica-cookies`, `accesibilidad`, `mapa-web`. En cada una, añade un bloque
**HTML personalizado** y pega el contenido del archivo correspondiente. Usa una plantilla de **ancho completo** y sin título.

Ajustes → Lectura → «Una página estática» → elige la de inicio.

## 3. Cabecera, pie y estilos
- `wordpress/head.html`: pégalo en la cabecera (`<head>`) con el plugin **WPCode** (ubicación «Cabecera del sitio»).
  Carga el CSS y activa las animaciones.
- `wordpress/cabecera.html`: es la barra superior y el menú. Ponla al principio del `<body>` (WPCode → «Cuerpo, inicio») o en
  `header.php` del tema hijo. Oculta la cabecera propia del tema.
- `wordpress/pie.html`: pie, botón de volver arriba, barra móvil, banner de cookies y el JavaScript.
  Ponlo al final (WPCode → «Pie del sitio») o en `footer.php`. **No hace falta cargar `main.js` aparte.**

## 4. SEO
- `wordpress/seo-paginas.md` tiene el título SEO y la meta descripción de cada página: pégalos en Yoast SEO o Rank Math.
- El marcado para Google (restaurante, horario, carta, preguntas frecuentes) está en los HTML completos de la raíz,
  dentro de `<script type="application/ld+json">`. Pégalo en cada página con WPCode o con el campo de esquema de Rank Math.
- Cuando tengas el dominio: `python3 tools/build.py https://www.tu-dominio.es` y vuelve a copiar los archivos de `wordpress/`.
  Sube también `sitemap.xml` y `robots.txt` generados, o deja que Yoast/Rank Math creen los suyos y no subas estos.

## 5. Formulario de contacto
En la página Contacto, sustituye el bloque `<form class="form">…</form>` por un formulario de **Contact Form 7** o **WPForms**
(campos: nombre, correo, teléfono, mensaje y casilla de aceptar la política de privacidad). Añade
`class="form"` al formulario si quieres que herede los estilos. Activa el antispam (reCAPTCHA o Akismet).

## 6. Reservas
El botón «Reservar mesa» abre el sistema de Qamarero. No requiere nada más.

## Comprobaciones antes de publicar
- Rellenar los datos fiscales en Aviso legal y Política de privacidad (resaltados en amarillo con «COMPLETAR»).
- Probar en móvil el menú, el aviso de cookies y el mapa (solo carga tras aceptar).
- Revisar que el horario de `tools/build.py` y de `assets/js/main.js` coincide con el oficial.
