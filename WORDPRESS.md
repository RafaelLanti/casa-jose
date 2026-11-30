# Pasar la web a WordPress

## Opción rápida (sin tema propio)
1. Copia `assets/` a `wp-content/uploads/casa-jose/` (por FTP o gestor de archivos).
2. En **Apariencia → Personalizar → CSS adicional** pega el contenido de `assets/css/main.css`.
   Cambia las rutas `assets/img/...` por `/wp-content/uploads/casa-jose/assets/img/...` en el HTML.
3. Crea cada página (Inicio, Carta, Vinos…) y en el editor añade un bloque **HTML personalizado**
   con el contenido de `wordpress/paginas/<pagina>.html` (solo el `<main>`, sin cabecera ni pie).
4. Usa una plantilla **de ancho completo / sin cabecera** (o el editor de sitios) y crea el menú en **Apariencia → Menús**.
5. Pega `assets/js/main.js` con un plugin tipo *WPCode* (pie de página), o encola el archivo.

## Opción recomendada (tema hijo)
Crea un tema hijo y en `functions.php`:
```php
add_action('wp_enqueue_scripts', function () {
  $u = get_stylesheet_directory_uri() . '/casa-jose/';
  wp_enqueue_style('cj', $u . 'assets/css/main.css', [], '1.0');
  wp_enqueue_script('cj', $u . 'assets/js/main.js', [], '1.0', true);
});
```
Copia `assets/` a `casa-jose/` dentro del tema y en cada página usa el HTML de `wordpress/paginas/`.
Las cabeceras y pies (`<header>`, `<footer>`, banner de cookies) están en `tools/build.py` (`header()` y `FOOT`) para llevarlos a `header.php` / `footer.php`.

## SEO en WordPress
Los `<title>`, descripciones y datos estructurados (JSON-LD) están en cada HTML completo de la raíz. En WordPress cópialos a
Yoast/Rank Math (título SEO, descripción) y pega el JSON-LD con WPCode en la cabecera.

## Formulario
Sustituye el `<form>` por un shortcode de **Contact Form 7** o **WPForms**, manteniendo la casilla de privacidad.
