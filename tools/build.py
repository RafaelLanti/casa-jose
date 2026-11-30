#!/usr/bin/env python3
"""Genera todas las páginas HTML de Casa José.
Uso:  python3 tools/build.py https://www.tu-dominio.es
Sin argumento usa el marcador de dominio. Regenera también sitemap.xml, robots.txt
y las versiones para WordPress (carpeta wordpress/paginas)."""
import sys, os, json, html, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = (sys.argv[1] if len(sys.argv) > 1 else "https://DOMINIO-PENDIENTE.es").rstrip("/")
E = html.escape

NAME = "Casa José"; TEL = "957 16 22 32"; TELI = "+34957162232"
MAIL = "casajosetabernamontoro@gmail.com"
ADDR = "Plaza de España, 13"; CP = "14600"; CITY = "Montoro (Córdoba)"
FB = "https://www.facebook.com/tabernacasajose"; IG = "https://www.instagram.com/casajosetaberna/"
BOOK = "https://booking.qamarero.com/new-reservation/aa48eb07-c0fc-451c-87aa-0807f19b1220"
MAPEMBED = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3142.900549482105!2d-4.383784488307261!3d38.02609789752532!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0xd6c57cb721957c9%3A0x5036295fcf9c9281!2sCasa%20Jose!5e0!3m2!1ses!2ses!4v1796057955617!5m2!1ses!2ses"
MAPLINK = "https://www.google.com/maps/search/?api=1&query=Casa+Jose+Plaza+de+Espa%C3%B1a+13+Montoro"
P = '<span class="pendiente">[COMPLETAR: %s]</span>'
def pend(t): return P % t

def img(n, w=1600): return f"assets/img/{n}-{w}.webp"
def pic(n, alt, cls="", w=None, sizes="(max-width:800px) 100vw, 50vw", lazy=True, extra=""):
    ws = w or (800, 1600)
    ss = ", ".join(f"{img(n, x)} {x}w" for x in ws)
    return (f'<img class="{cls}" src="{img(n, ws[min(1,len(ws)-1)])}" srcset="{ss}" sizes="{sizes}" '
            f'width="1600" height="1067" alt="{E(alt)}"{" loading=lazy decoding=async" if lazy else ""} {extra}>')

# ------------------------------------------------------------------ CARTA
def d(n, p=None, desc=""):
    return (n, p, desc)
TABERNA = [
 ("Tostas brioche", [d("Tartar de atún y mazamorra","7,90 €"),d("Tartar de salmón y aguacate","7,90 €"),d("Pata de pulpo asado","9,90 €"),d("Torrezno de Soria crujiente","6,90 €"),d("Secreto ibérico","7,50 €"),d("Foie y rulo de cabra","7,50 €"),d("Carrillada ibérica","6,90 €")]),
 ("Tostas crujientes", [d("Anchoa del Cantábrico","3,50 €"),d("Mojama de atún rojo","5,50 €"),d("Lomo de sardina ahumada","4,50 €"),d("Salmón con queso fresco","4,00 €")]),
 ("Molletes y burgers", [d("Lomo con tomate","5,00 €"),d("Pollo crujiente","6,00 €"),d("Calamaritos","6,00 €"),d("Serranito","7,00 €"),d("Sardina ahumada, mazamorra y mermelada de tomate","7,00 €"),d("Vegetal","6,00 €"),d("Anchoas","8,00 €"),d("Salmón con rulo de cabra","6,00 €"),d("Burger especial de invierno","11,50 €"),d("Wrap de pollo kebab","6,50 €"),d("Wrap de pollo crujiente","6,00 €")]),
 ("Para compartir", [d("Jamón ibérico de Los Pedroches","13 / 23 €","media ración / ración"),d("Selección de quesos de la casa","10 / 18 €","media ración / ración"),d("Ensaladilla Casa José","9,80 €"),d("Salmorejo cordobés","10,80 €"),d("Mazamorra, sardina ahumada y manzana","9,50 / 15,80 €","media ración / ración"),d("Nuestras bravas","9,90 €"),d("Berenjenas con dúo de miel","10,90 €"),d("Calamaritos fritos","13,80 €"),d("Torta de camarones","2,90 €","unidad"),d("Surtido de croquetas de la casa","13,80 €"),d("Croquetas de jamón ibérico","8 / 13,80 €","media ración / ración"),d("Lechón ibérico frito","17,90 €"),d("Flamenquín de presa","12,00 €"),d("Papas paleta y huevos de corral","15,00 €"),d("Pimientos rellenos de angus","Consultar"),d("Callos, patas y morros","Consultar"),d("Virutas de torrezno","13,90 €")]),
]
NEO = [
 ("Arte de compartir", [d("Jamón ibérico de Los Pedroches","22,90 €"),d("Selección de nuestros mejores quesos","18,00 €"),d("Tosta de lomo de anchoa, queso fresco y cherry","4,00 €"),d("Tosta de sardina ahumada","4,50 €"),d("Salmorejo con bacalao y naranja","15,80 €"),d("Mazamorra, sardina ahumada, manzana y uvas pasas","15,80 €"),d("Nuestras bravas","9,90 €"),d("Berenjenas fritas","10,90 €"),d("Surtido de croquetas de la casa","13,80 €")]),
 ("Raíces y brotes", [d("Hijas vivas, perdiz en escabeche y foie","19,90 €"),d("Alcachofas al oloroso y torreznos de Soria","18,90 €"),d("Salteado de setas de temporada y presa ibérica","19,90 €"),d("Verduras braseadas de la huerta y trufa de temporada","17,90 €"),d("Puerros a la brasa, mazamorra y cecina","18,20 €")]),
 ("Tesoros del mar", [d("Tataki de atún rojo, mazamorra y sésamo","21,90 €"),d("Pulpo asado y parmentier de boniato","22,90 €"),d("Rodaballo a la brasa, trompetillas y consomé","24,00 €"),d("Lomo de bacalao con crema de ajo sopero","22,00 €")]),
 ("Origen y fuego", [d("Presa ibérica marinada, con productos de la huerta","24,90 €"),d("Costilla de vaca angus a baja temperatura","19,50 €"),d("Canelones de confit de pato, bechamel de foie y trufa","21,90 €"),d("Lingote de cochinillo a baja temperatura","23,90 €"),d("Lasaña de rabo de vacuno y bechamel de berenjena","22,90 €"),d("Steak tartar de vaca en su tuétano","23,00 €"),d("Lomo de ciervo, frutas del bosque y risotto de trompetillas","22,90 €"),d("Carrillada de cerdo ibérico y parmentier de patata","19,90 €"),d("Flamenquín de presa ibérica","12,00 €"),d("Lechón ibérico o de Los Pedroches","17,90 €"),d("Carpaccio de manitas de cerdo","17,00 €")]),
 ("Recuerdos dulces", [d("Crepe y arroz con leche de la casa","7,90 €"),d("Coulant (negro o pistacho) con helado de la casa","6,90 €"),d("Tarta de queso con helado de la casa","6,90 €"),d("Torrija de la abuela","7,90 €"),d("Carrot cake","6,90 €"),d("Pastel de Lotus","6,90 €")]),
]
# (nombre, bodega/uva, cata, precio)
VINOS = [
 ("D.O. Montilla-Moriles · Generosos (copa)", [
  ("Gran Barquero Palo Cortado","Pedro Ximénez · Pérez Barquero · 25 años","Ámbar con ribetes cobrizos; azúcar tostado, piel de naranja y frutos secos. Salino y equilibrado.","6 €"),
  ("Gran Barquero Amontillado","Pedro Ximénez · Pérez Barquero","Crianza biológica bajo velo de flor y después oxidativa; maderas y avellanas, estructura consistente.","5 €"),
  ("Gran Barquero Pedro Ximénez","Pedro Ximénez asoleada · Pérez Barquero","Caoba intenso; higos, ciruelas, café y chocolate. Potente, cálido y persistente.","5 €"),
  ("Gran Barquero Fino","Pedro Ximénez · Pérez Barquero · 10 años bajo flor","Amarillo pálido; seco, almendras y notas tostadas.","3,70 €"),
  ("Gran Barquero Oloroso","Pedro Ximénez · Pérez Barquero · 25 años","Aromas a maderas, pasas y especias; seco y aterciopelado, con un ligero amargor final.","5 €")]),
 ("Blancos y espumosos", [
  ("Pazo de San Mauro","Albariño y Loureiro","Aromático, herbáceo y cítrico; fresco y de final largo.","29,50 €"),
  ("QuintaLuna","Verdejo · Ossian · V.T. Castilla y León","Frutas de hueso y cítricos; graso, profundo y fresco.","19,50 €"),
  ("Polvorete","Godello · Emilio Moro · D.O. Bierzo","Flores blancas y fruta fresca.","17,80 €"),
  ("Habla de Ti","Sauvignon blanc · Bodegas Habla · Extremadura","Intenso, con mango y hoja de tomate; fresco y agradable.","18,80 €"),
  ("Anna de Codorníu","Cava · Chardonnay, Parellada, Xarel·lo y Macabeo","Burbuja fina; frutas tropicales y cítricos, suave y refrescante.","22,50 €"),
  ("Josep Masachs","Cava · Xarel·lo, Parellada y Macabeo","Avellana, manzana y pera; final largo y mineral.","22,50 €"),
  ("Protos Verdejo","Verdejo","Manzana, piña e hinojo; fresco y equilibrado.","17,80 €"),
  ("Barbazul Chardonnay (Cádiz)","Chardonnay · Huerta de Albalá","Hierbabuena y flores blancas; vivo y frutal.","18,80 €"),
  ("Taberner Blanc de Noir (Cádiz)","Merlot · Huerta de Albalá","Mango y maracuyá; entrada fresca y retrogusto afrutado.","28,80 €")]),
 ("Rioja", [
  ("Marqués de Murrieta (reserva)","Tempranillo, graciano, mazuelo y garnacha","Fresas y cerezas, eucalipto y tomillo; taninos pulidos y final largo.","41,50 €"),
  ("Muga Crianza","Tempranillo, garnacha, mazuelo y graciano · 22 meses en barrica","Frambuesa, vainilla y regaliz; equilibrado y de final muy largo.","29,90 €"),
  ("Marqués de Vargas (reserva)","Tempranillo, mazuelo y garnacha · 18 meses en roble francés","Cereza picota; fino, elegante y fresco.","29,90 €"),
  ("Martínez Lacuesta Selecto","Tempranillo, graciano y mazuelo","Fruta roja; sabroso, ligero y fresco.","17,80 €"),
  ("Martínez Lacuesta Hinia","Tempranillo, graciano y mazuelo","Fruta negra, notas balsámicas, vainilla y chocolate.","26,90 €"),
  ("Martínez Lacuesta La Sucursal","Tempranillo","Fruta roja, clavo, pimienta y regaliz.","39,90 €"),
  ("Jesús Madrazo","Graciano, garnacha, maturana y tempranillo · 18 meses en barrica","Balsámico y mineral; flores, café, tabaco y regaliz.","28,80 €"),
  ("El Andén de la Estación","Tempranillo · Muga · 14 meses en barrica","Cedro y tostados; taninos finos, redondo.","22,50 €"),
  ("Carlos Serres Crianza","Tempranillo · 14 meses en roble","Fruta roja madura y regaliz; fresco y frutal.","17,50 €")]),
 ("Ribera del Duero", [
  ("Hito","Tempranillo · Cepa 21 · roble francés","Expresivo; equilibrado y de paso suave.","20,90 €"),
  ("La Capilla Crianza","Tinta del País y merlot","Fresco, vivo y elegante; taninos densos.","28,50 €"),
  ("Malabrigo","Tempranillo · Cepa 21 · añada 2021","Fruta negra madura y toques balsámicos; largo y goloso.","44,50 €"),
  ("Finca Resalso","Tempranillo · Emilio Moro · añada 2020","Frutos rojos; tanino maduro y postgusto largo.","19,30 €"),
  ("Emilio Moro","Tempranillo · añada 2018","Barrica nueva, fruta madura y especias; potente y estructurado.","29,90 €"),
  ("Malleolus","Tempranillo · Emilio Moro · roble francés","Concentrado; amplio y carnoso, de postgusto largo.","45,90 €"),
  ("Protos 9 meses ecológico","Tempranillo · 9 meses en roble francés","Fruta roja y negra, ligeros tostados; goloso y fresco.","19,90 €"),
  ("Conde de San Cristóbal Crianza","Tempranillo y merlot · Marqués de Vargas","Ciruela y fruta roja, monte mediterráneo; mineral y largo.","28,60 €"),
  ("Misiva","Tempranillo · Finca de Azabache · joven con 6 meses de barrica","Fruta negra, toffee y vainilla; redondo.","18,90 €"),
  ("Raíz de Guzmán 9 meses","Tempranillo · roble francés","Cerezas y frambuesas, vainilla; cremoso y fresco.","18,80 €"),
  ("Bosque de Matasnos","Tempranillo, merlot, malbec y garnacha · 12 meses","Fruta negra y especias; suave, con volumen y retrogusto largo.","45,80 €"),
  ("Cepa 21","Tempranillo · añada 2017","Equilibrado, con especias y balsámicos; potente.","29,90 €"),
  ("Protos '27","Tempranillo · 16 meses en roble francés","Frutos maduros, dulce y tostados; sabroso y fino.","32,50 €"),
  ("La Felisa ecológico","Tinto fino · Emilio Moro · sin sulfitos añadidos","Grosellas y moras frescas; persistente y de acidez equilibrada.","37,90 €"),
  ("Carroa","Tempranillo · vendimia manual · 8 meses en roble francés","Aterciopelado y sabroso; frutas rojas y vainilla.","43,50 €")]),
 ("Otras denominaciones", [
  ("Prima (Toro)","Tinta de Toro y garnacha","Fruta roja y flores; fresco, jugoso y cremoso.","19,50 €"),
  ("Descalzos Viejos (Ronda)","Garnacha, syrah y merlot · D.O. Sierra de Málaga","Frutos negros y balsámicos; tanino potente e integrado.","19,90 €"),
  ("Joaquín Rebolledo (Mencía)","Mencía · D.O. Valdeorras","Moras y frambuesas, notas minerales; carnoso y armónico.","18,80 €"),
  ("Habla del Silencio (Extremadura)","Syrah, cabernet sauvignon, tempranillo y cabernet franc","Cereza, menta, pimienta y grafito; goloso y carnoso.","19,90 €"),
  ("Gotas (Extremadura)","Tempranillo y syrah","Fresa, rosa y mermelada de frutos rojos; fácil de beber.","18,90 €"),
  ("José Manuel Corrales (Valdepeñas)","Tempranillo","Frutos rojos; entrada dulce y estructurada. Ideal con cerdo ibérico.","36,90 €"),
  ("JP. Chenet (Francia)","Cabernet sauvignon y syrah · Pays d'Oc","Cereza, grosella y regaliz.","17,90 €"),
  ("Barbazul Tinto (Cádiz)","Syrah, merlot, cabernet sauvignon y tintilla de Rota","Fruta roja y flores silvestres; fresco y estructurado.","19,90 €"),
  ("Taberner (Cádiz)","Syrah · 24 meses en roble francés","Fruta roja madura y algarroba; potente y equilibrado.","28,90 €"),
  ("Luz de Ánimas (Cádiz)","Palomino, tintilla y syrah","Joven y fresco, frutal; ideal con ternera blanca o cocidos.","28,90 €")]),
]

def dish(x):
    n, p, desc = x
    pr = f'<span class="dish__price">{E(p)}</span>' if p else ""
    ds = f'<p class="dish__desc">{E(desc)}</p>' if desc else ""
    return f'<li class="dish"><div class="dish__head"><h4 class="dish__name">{E(n)}</h4><span class="dish__dots" aria-hidden="true"></span>{pr}</div>{ds}</li>'
def sec_dishes(secs):
    out = ""
    for t, items in secs:
        i = re.sub(r"[^a-z]+", "-", t.lower().replace("í","i").replace("é","e").replace("á","a").replace("ó","o")).strip("-")
        out += f'<div class="menu-sec" id="{i}"><h3>{E(t)}</h3><ul class="menu-list">{"".join(dish(x) for x in items)}</ul></div>'
    return out
def chips(secs):
    r = ""
    for t, _ in secs:
        i = re.sub(r"[^a-z]+", "-", t.lower().replace("í","i").replace("é","e").replace("á","a").replace("ó","o")).strip("-")
        r += f'<a href="#{i}">{E(t)}</a>'
    return f'<nav class="chips" aria-label="Categorías">{r}</nav>'

# ------------------------------------------------------------------ HORARIO
HORARIO = [  # (día, tramos) de lunes a domingo
 ("Lunes", []),
 ("Martes", [("20:00","24:00")]),
 ("Miércoles", [("20:00","24:00")]),
 ("Jueves", [("12:30","16:00"),("20:00","24:00")]),
 ("Viernes", [("13:00","16:00"),("20:00","1:00")]),
 ("Sábado", [("13:00","16:00"),("20:00","2:00")]),
 ("Domingo", [("13:00","16:00"),("20:00","24:00")]),
]
JSDAY = [1,2,3,4,5,6,0]
DAYN = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
def tramos(t): return "Cerrado" if not t else ", ".join(f"{a}–{b}" for a,b in t)
def t24(x):
    h, m = x.split(":"); return f"{int(h)%24:02d}:{m}"
def hours_table(cls=""):
    rows = "".join(f'<tr data-d="{JSDAY[i]}"><th scope="row">{d}</th><td>{tramos(t)}</td></tr>' for i,(d,t) in enumerate(HORARIO))
    return f'<table class="hours {cls}"><caption class="sr-only">Horario de apertura de Casa José</caption><tbody>{rows}</tbody></table>'
HORARIO_TXT = ("Cerramos los lunes. Martes y miércoles abrimos de 20:00 a 24:00. El jueves, de 12:30 a 16:00 y de 20:00 a 24:00. "
               "Viernes y sábado, de 13:00 a 16:00 y por la noche de 20:00 a 1:00 (viernes) o a 2:00 (sábado). El domingo, de 13:00 a 16:00 y de 20:00 a 24:00.")
OPEN_LD = [{"@type":"OpeningHoursSpecification","dayOfWeek":DAYN[i],"opens":t24(a),"closes":t24(b)} for i,(d,t) in enumerate(HORARIO) for a,b in t]

# ------------------------------------------------------------------ PLANTILLA
NAV = [("index.html","Inicio"),("el-restaurante.html","El restaurante"),("carta.html","Carta"),("vinos.html","Vinos"),("galeria.html","Galería"),("contacto.html","Horario y contacto")]
ICO = {
 "calendar":'<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 "book":'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z"/><path d="M9 9h6M9 13h6"/></svg>',
 "clock":'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "pin":'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
}

def header(cur):
    li = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="site-header">
<div class="topbar"><div class="topbar__in"><a class="status" href="contacto.html#horario"><span class="dot" aria-hidden="true"></span><span class="js-status">Ver horario</span></a>
<span class="topbar__links"><a href="tel:{TELI}">Llamar<span class="hide-m">: {TEL}</span></a><a href="{MAPLINK}" target="_blank" rel="noopener">Cómo llegar</a></span></div></div>
<div class="bar"><a class="logo" href="index.html" aria-label="Casa José, inicio"><img src="assets/img/logo-nombre.png" width="420" height="149" alt="Casa José"><small>Montoro</small></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span class="nav-toggle__ico" aria-hidden="true"></span><span class="nav-toggle__t">Menú</span></button>
<nav class="nav" id="nav" aria-label="Principal">{li}<a class="nav-call" href="tel:{TELI}">Llamar: {TEL}</a><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Reservar mesa</a></nav></div></header>'''

FOOT = f'''<footer class="site-footer"><div class="foot">
<div><a href="index.html" aria-label="Casa José, inicio"><img class="foot-logo" src="assets/img/logo-casa-jose.png" width="640" height="647" alt="Casa José" loading="lazy"></a><p>Restaurante y taberna en la Plaza de España de Montoro (Córdoba). Cocina andaluza con producto de la tierra y vistas al Guadalquivir.</p>
<div class="social"><a href="{FB}" rel="noopener me" target="_blank">Facebook</a><a href="{IG}" rel="noopener me" target="_blank">Instagram</a></div></div>
<div><h2>Visítanos</h2><address style="font-style:normal">{ADDR}<br>{CP} {CITY}<br><a href="tel:{TELI}">{TEL}</a><br><a href="mailto:{MAIL}">{MAIL}</a></address>
<h2 style="margin-top:1.4rem">Horario</h2>{hours_table("hours--sm")}</div>
<div><h2>Explora</h2><ul><li><a href="el-restaurante.html">El restaurante</a></li><li><a href="carta.html">Carta</a></li><li><a href="vinos.html">Vinos</a></li><li><a href="galeria.html">Galería</a></li><li><a href="contacto.html">Horario y contacto</a></li><li><a href="{BOOK}" target="_blank" rel="noopener">Reservar mesa</a></li></ul></div>
<div><h2>Legal</h2><ul><li><a href="aviso-legal.html">Aviso legal</a></li><li><a href="politica-privacidad.html">Política de privacidad</a></li><li><a href="politica-cookies.html">Política de cookies</a></li><li><a href="accesibilidad.html">Accesibilidad</a></li><li><a href="mapa-web.html">Mapa web</a></li></ul></div>
</div><div class="foot-bottom"><span>© 2026 Casa José · Restaurante en Montoro, Córdoba</span><button type="button" data-cookies>Configurar cookies</button></div></footer>
<button class="totop" type="button" aria-label="Volver arriba" hidden>↑</button>
<div class="m-bar"><a href="tel:{TELI}">Llamar</a><a href="{BOOK}" target="_blank" rel="noopener">Reservar</a><a href="{MAPLINK}" target="_blank" rel="noopener">Cómo llegar</a></div>
<div class="cookie" role="dialog" aria-labelledby="ck-t" hidden><h2 id="ck-t" tabindex="-1">Cookies y mapa</h2>
<p>Usamos almacenamiento técnico para recordar tu elección. El mapa de Google solo se carga si lo aceptas. Más información en la <a href="politica-cookies.html">política de cookies</a>.</p>
<div class="cookie__cfg" hidden><label><input type="checkbox" checked disabled> Técnicas (necesarias)</label><label><input type="checkbox" id="ck-maps"> Contenido de Google Maps</label></div>
<div class="btns"><button class="btn" type="button" data-ck="all">Aceptar</button><button class="btn alt" type="button" data-ck="none">Rechazar</button><button class="btn alt" type="button" data-ck="cfg">Configurar</button><button class="btn" type="button" data-ck="save" hidden>Guardar</button></div></div>
<script src="assets/js/main.js" defer></script>'''

def ld(obj): return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

REST_LD = {"@context":"https://schema.org","@type":"Restaurant","@id":SITE+"/#restaurante","name":NAME,"alternateName":["Taberna Casa José","Restaurante Neo","La Botica"],
 "description":"Restaurante y taberna en la Plaza de España de Montoro (Córdoba) con vistas al Guadalquivir. Cocina andaluza actual, presa ibérica, salmorejo cordobés, vinos de Montilla-Moriles y cervecería La Botica.",
 "url":SITE+"/","image":[SITE+"/assets/img/og-casa-jose-montoro.jpg"],"logo":SITE+"/assets/img/logo-casa-jose.png","telephone":TELI,"email":MAIL,"priceRange":"€€","servesCuisine":["Andaluza","Española","Tapas","Cordobesa"],
 "hasMenu":SITE+"/carta.html","menu":SITE+"/carta.html","acceptsReservations":True,"openingHoursSpecification":OPEN_LD,
 "address":{"@type":"PostalAddress","streetAddress":ADDR,"postalCode":CP,"addressLocality":"Montoro","addressRegion":"Córdoba","addressCountry":"ES"},
 "geo":{"@type":"GeoCoordinates","latitude":38.0261,"longitude":-4.3838},"sameAs":[FB,IG],"hasMap":MAPLINK}

PAGES = {}
def page(file, title, desc, body, hero_img="og-casa-jose-montoro.jpg", crumbs=None, robots="index,follow", og_img="og-casa-jose-montoro.jpg", extra_ld=None, wp=None):
    url = SITE + "/" + ("" if file == "index.html" else file)
    bc = ""
    if crumbs:
        items = [("Inicio", SITE + "/")] + [(t, SITE + "/" + h) for t, h in crumbs]
        bc = ld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,"item":u} for i,(t,u) in enumerate(items)]})
    extra = "".join(ld(x) for x in (extra_ld if isinstance(extra_ld, list) else [extra_ld] if extra_ld else []))
    lds = (ld(REST_LD) if file in ("index.html","contacto.html") else "") + bc + extra
    head = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots},max-image-preview:large"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="es" href="{url}">
<meta name="theme-color" content="#0d0d0c"><meta name="author" content="Casa José">
<meta name="geo.region" content="ES-CO"><meta name="geo.placename" content="Montoro"><meta name="geo.position" content="38.0261;-4.3838"><meta name="ICBM" content="38.0261, -4.3838">
<meta property="og:locale" content="es_ES"><meta property="og:type" content="{'restaurant.restaurant' if file=='index.html' else 'website'}"><meta property="og:site_name" content="Casa José · Montoro">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{SITE}/assets/img/{og_img}">
<link rel="icon" href="assets/img/icon-192.png" sizes="192x192"><link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png"><link rel="manifest" href="manifest.webmanifest">
<script>document.documentElement.className+=" js"</script>
<link rel="stylesheet" href="assets/css/main.css">{lds}</head>
<body>
'''
    PAGES[file] = head + header(file) + f'<main id="contenido">{body}</main>\n' + FOOT + "\n</body></html>\n"
    if wp: PAGES["__wp__" + file] = body

def hero(n, h1, lead, eyebrow, btns="", info=False, big=False, crumb=None):
    h = "".join(f'<span class="l"><span>{E(l)}</span></span>' for l in h1.split("|"))
    bc = f'<nav class="crumb" aria-label="Migas de pan"><a href="index.html">Inicio</a><span aria-hidden="true">›</span><span aria-current="page">{E(crumb)}</span></nav>' if crumb else ""
    bg = pic(n, "", lazy=False, sizes="100vw", w=(800,1600,2400) if n=="comedor-vistas-guadalquivir" else (800,1600), extra='fetchpriority="high"').replace('alt=""','alt="" role="presentation"')
    return f'''<section class="hero{"" if big else " hero--page"}"><div class="hero__bg">{bg}</div>
<div class="hero__in">{bc}<span class="eyebrow">{E(eyebrow)}</span><h1 class="{"h-xl" if big else ""}">{h}</h1><p class="lead">{E(lead)}</p>{btns}</div></section>'''

def cta(t, p):
    return f'<section class="section cta"><div class="wrap"><h2 class="h-lg">{t}</h2><p style="max-width:52ch;margin-inline:auto">{p}</p><div class="btns"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Reservar mesa online</a><a class="btn alt" href="tel:{TELI}">Llamar al {TEL}</a></div></div></section>'

def quick():
    it = [(BOOK,"calendar","Reservar mesa","Online en un minuto",' target="_blank" rel="noopener"'),("carta.html","book","Ver la carta","Platos y precios",""),("#horario","clock","Horario","De martes a domingo",""),(MAPLINK,"pin","Cómo llegar","Plaza de España, 13",' target="_blank" rel="noopener"')]
    return '<section class="quick" aria-label="Accesos rápidos"><ul>' + "".join(f'<li><a class="q" href="{h}"{x}>{ICO[i]}<strong>{t}</strong><span>{s}</span></a></li>' for h,i,t,s,x in it) + '</ul></section>'

def mapbox(extra=""):
    return f'<div class="map-box" data-src="{MAPEMBED}"><div class="map-ph"><p>El mapa de Google se carga con tu consentimiento.</p><button class="btn" type="button" data-load-map>Cargar mapa</button><a class="btn alt" href="{MAPLINK}" target="_blank" rel="noopener">Abrir en Google Maps</a></div></div>'

def horario_section(cls="on-dark-2"):
    return f'''<section class="section {cls}" id="horario"><div class="wrap split split--top"><div><span class="eyebrow">Horario</span><h2 class="h-lg">Cuándo abrimos</h2>
<p class="lead js-status-box"><strong class="js-status">Consulta el horario completo</strong></p>{hours_table()}
<p class="muted small">En festivos y puentes el horario puede cambiar; ante la duda, llámanos al <a href="tel:{TELI}">{TEL}</a>.</p></div>
<div><span class="eyebrow">Cómo llegar</span><h2 class="h-lg">Plaza de España, 13</h2><p class="lead">{CP} Montoro, Córdoba. Estamos en el centro del pueblo, en la plaza principal.</p>
<div class="btns" style="margin-bottom:1.6rem"><a class="btn" href="{MAPLINK}" target="_blank" rel="noopener">Cómo llegar</a><a class="btn alt" href="tel:{TELI}">Llamar</a></div>{mapbox()}</div></div></section>'''

FAQ = [
 ("¿Dónde está Casa José?", "Estamos en la Plaza de España, 13, en el centro de Montoro (Córdoba), en el Alto Guadalquivir. Desde la página de contacto puedes abrir la ubicación en Google Maps."),
 ("¿Cuál es el horario del restaurante?", HORARIO_TXT),
 ("¿Cómo puedo reservar mesa?", f"Puedes reservar online en pocos pasos desde esta web o llamando al {TEL}. Si venís en grupo, llámanos y organizamos la mesa."),
 ("¿Qué platos típicos de Córdoba puedo probar?", "Salmorejo cordobés, flamenquín de presa ibérica, jamón ibérico de Los Pedroches, berenjenas con dúo de miel, lechón ibérico y presa ibérica marinada. De postre, torrija de la abuela o tarta de queso."),
 ("¿Tienen vinos de Montilla-Moriles?", "Sí. Tenemos Fino, Amontillado, Palo Cortado, Oloroso y Pedro Ximénez de Gran Barquero por copa, además de Rioja, Ribera del Duero, blancos, espumosos y vinos de Cádiz."),
 ("¿Hay opciones para alergias o intolerancias?", "Cuéntanoslo al reservar o antes de pedir y te indicamos qué platos se adaptan a ti."),
 ("¿Qué diferencia hay entre la taberna, Neo y La Botica?", "La taberna es la barra de tostas, molletes y raciones para tapear. Neo es el comedor de mantel, con cocina de producto, brasa y postres de la casa. La Botica es la cervecería, con depósitos de cobre y fotografías antiguas del pueblo."),
]
FAQ_LD = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
def faq_html():
    return '<div class="faq">' + "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in FAQ) + '</div>'

def featured(items): return '<ul class="menu-list">' + "".join(dish(x) for x in items) + "</ul>"

# ---------------- INICIO
HOME = hero("comedor-vistas-guadalquivir", "Restaurante y taberna|en Montoro.", "Cocina andaluza con producto de Córdoba, en la Plaza de España y con el Guadalquivir a los pies del comedor.", "Casa José · Plaza de España",
  f'<div class="btns"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Reservar mesa</a><a class="btn alt" href="carta.html">Ver la carta</a></div>', big=True)
HOME += quick()
HOME += f'''<section class="section on-paper intro"><img class="mark" src="assets/img/logo-marca.png" alt="" aria-hidden="true" width="320" height="324" loading="lazy"><div class="wrap split"><div><span class="eyebrow">Casa José</span><h2 class="h-lg">Restaurante en Montoro con vistas al Guadalquivir</h2></div>
<div><p class="lead">Casa José es un restaurante y taberna en la Plaza de España de Montoro, en pleno casco histórico de esta localidad cordobesa del Alto Guadalquivir. Desde las mesas junto al ventanal se ven las casas blancas del pueblo, el río y el olivar.</p>
<p>Aquí se viene a comer cocina andaluza con producto de la tierra: salmorejo cordobés, jamón ibérico de Los Pedroches, flamenquín de presa, lechón ibérico, pescados a la brasa y postres caseros como la torrija de la abuela. Para tapear tienes la taberna, con tostas, molletes y raciones, y para tomar una cerveza, La Botica.</p>
<p class="muted">¿Buscas dónde comer en Montoro, tapas en Montoro o un restaurante con vistas cerca de Córdoba? Reserva online o llámanos al {TEL}.</p><a class="link-arrow" href="el-restaurante.html">Conoce el restaurante</a></div></div></section>
<section class="section"><div class="wrap"><span class="eyebrow">Tres espacios</span><h2 class="h-lg">Taberna, restaurante y cervecería en Montoro</h2>
<div class="spaces">
<article class="card">{pic("mesa-ventanal-montoro","Mesa preparada junto al ventanal con vistas a Montoro",sizes="(max-width:980px) 100vw, 45vw")}<h3>Restaurante Neo</h3><p>El comedor acristalado, con manteles y vistas al pueblo y al río. Cocina de compartir, brasa y postres de la casa.</p><a class="link-arrow" href="carta.html#restaurante-neo">Ver la carta de Neo</a></article>
<article class="card">{pic("barra-taberna-casa-jose","Barra de la Taberna Casa José con vigas de madera y copas colgadas",sizes="(max-width:980px) 100vw, 30vw")}<h3>Taberna</h3><p>Tostas, molletes y raciones en la barra. Para tapear con calma.</p><a class="link-arrow" href="carta.html#taberna">Ver la carta de taberna</a></article>
<article class="card">{pic("cerveceria-la-botica","Cervecería La Botica con depósitos de cobre",sizes="(max-width:980px) 100vw, 30vw")}<h3>La Botica</h3><p>Cervecería con depósitos de cobre y fotografías antiguas del pueblo.</p><a class="link-arrow" href="el-restaurante.html#la-botica">Descubre La Botica</a></article></div></div></section>
<section class="band"><div class="band__bg">{pic("vistas-montoro-ventanal","Vistas de las casas blancas de Montoro desde el ventanal",sizes="100vw")}</div><div><span class="eyebrow">Desde el comedor</span><h2 class="h-lg">Montoro, enmarcado en el ventanal.</h2><p class="lead">Casas blancas, olivar y el meandro del Guadalquivir mientras comes.</p></div></section>
<section class="section on-dark-2"><div class="wrap"><span class="eyebrow">De nuestra carta</span><h2 class="h-lg">Cocina cordobesa para compartir</h2>
{featured([d("Salmorejo cordobés","10,80 €"),d("Berenjenas con dúo de miel","10,90 €"),d("Flamenquín de presa ibérica","12,00 €"),d("Jamón ibérico de Los Pedroches","13 / 23 €"),d("Lechón ibérico","17,90 €"),d("Pulpo asado y parmentier de boniato","22,90 €"),d("Presa ibérica marinada","24,90 €"),d("Torrija de la abuela","7,90 €")])}
<div class="btns"><a class="btn" href="carta.html">Ver la carta completa</a><a class="btn alt" href="vinos.html">Carta de vinos</a></div></div></section>
{horario_section("on-paper")}
<section class="section on-dark-2"><div class="wrap" style="max-width:860px"><span class="eyebrow">Preguntas frecuentes</span><h2 class="h-lg">Lo que más nos preguntan</h2>{faq_html()}</div></section>
{cta("Reserva tu mesa en Montoro", "Reserva online en un minuto o llámanos. Pregunta por la sala con vistas al reservar.")}'''
page("index.html", "Casa José · Restaurante y taberna en Montoro, Córdoba", "Restaurante y taberna en la Plaza de España de Montoro (Córdoba). Cocina andaluza, presa ibérica, salmorejo, vinos de Montilla-Moriles y vistas al Guadalquivir. Reserva online.", HOME, hero_img="comedor-vistas-guadalquivir-2400.webp", extra_ld=FAQ_LD, wp=1)

# ---------------- EL RESTAURANTE
R = hero("mural-historico-plaza-montoro", "Taberna, Neo|y La Botica.", "Tres espacios bajo un mismo techo en la Plaza de España de Montoro.", "El restaurante", crumb="El restaurante")
R += f'''<section class="section on-paper"><div class="wrap split"><div class="frame">{pic("salon-restaurante-neo","Salón del restaurante Neo en Montoro con mesas redondas y plantas",cls="reveal-img")}{pic("corchos-botellas-bodega","Corchos de botellas en la bodega",cls="inset reveal-img",sizes="25vw")}</div>
<div><span class="eyebrow">Restaurante Neo</span><h2 class="h-lg">Cocina de producto, a la brasa y para compartir.</h2><p class="lead">Neo es el comedor de mantel de Casa José en Montoro: un salón luminoso y una sala acristalada con vistas al pueblo. La carta se ordena en cuatro bloques —raíces y brotes, tesoros del mar, origen y fuego y recuerdos dulces— y mezcla recetas cordobesas con técnicas actuales.</p><p class="muted">Un mural antiguo de la plaza de Montoro recuerda dónde estás.</p><div class="btns"><a class="btn" href="carta.html#restaurante-neo">Carta de Neo</a></div></div></div></section>
<section class="section on-dark-2" id="taberna"><div class="wrap split split--rev"><div class="frame frame--dark">{pic("barra-taberna-casa-jose","Barra de la taberna de Casa José con vigas, copas y grifo de cerveza",cls="reveal-img")}</div>
<div><span class="eyebrow">Taberna Casa José</span><h2 class="h-lg">La barra de toda la vida.</h2><p class="lead">Tostas, molletes, serranitos y raciones para tapear en Montoro: croquetas de la casa, bravas, flamenquín de presa y el jamón ibérico de Los Pedroches.</p><div class="btns"><a class="btn" href="carta.html#taberna">Carta de taberna</a></div></div></div></section>
<section class="section on-paper" id="la-botica"><div class="wrap split"><div class="frame">{pic("cerveceria-la-botica","Cervecería La Botica con depósitos de cobre y fotografías antiguas",cls="reveal-img")}</div>
<div><span class="eyebrow">Cervecería</span><h2 class="h-lg">La Botica.</h2><p class="lead">Un rincón con depósitos de cobre, azulejos y fotografías antiguas del pueblo para tomar una cerveza con tapas.</p></div></div></section>
<section class="section on-dark-2"><div class="wrap split split--rev"><div class="frame frame--dark">{pic("bodega-vinos-guitarra","Bodega con botelleros de madera y una guitarra",cls="reveal-img")}</div>
<div><span class="eyebrow">Bodega</span><h2 class="h-lg">Vinos de Montilla-Moriles y mucho más.</h2><p class="lead">Generosos de Pérez Barquero por copa y una selección de Rioja, Ribera del Duero, blancos y vinos de Cádiz.</p><div class="btns"><a class="btn" href="vinos.html">Ver los vinos</a></div></div></div></section>
<section class="section on-paper"><div class="wrap split"><div class="frame frame--land">{pic("montoro-puente-casas-blancas","Puente de ladrillo y casas blancas de Montoro, Córdoba",cls="reveal-img")}</div>
<div><span class="eyebrow">Montoro</span><h2 class="h-lg">Comer en la Plaza de España de Montoro</h2><p class="lead">Casa José está en el corazón de Montoro, un pueblo blanco del Alto Guadalquivir en la provincia de Córdoba.</p>
<p>En la propia Plaza de España están la iglesia de San Bartolomé y el Ayuntamiento, antiguo Palacio Ducal de Alba y Montoro. A pocos minutos a pie queda el Puente de las Donadas, de 1498, y el entorno del pueblo incluye los meandros del Guadalquivir y el Parque Natural Sierra de Cardeña y Montoro. Un buen plan es pasear por el casco histórico y terminar con una comida o unas tapas con vistas.</p></div></div></section>
{horario_section("on-dark-2")}
{cta("Te esperamos en Montoro", "Comedor, barra o cervecería: reserva y nosotros nos encargamos del resto.")}'''
page("el-restaurante.html", "Restaurante Neo, taberna y La Botica en Montoro · Casa José", "Conoce Casa José: restaurante Neo, taberna y cervecería La Botica en la Plaza de España de Montoro (Córdoba), con vistas al Guadalquivir.", R, hero_img="mural-historico-plaza-montoro-1600.webp", crumbs=[("El restaurante","el-restaurante.html")], wp=1)

# ---------------- CARTA
def group(id_, title, intro, secs):
    return f'<section class="menu-group" id="{id_}"><div class="wrap"><span class="eyebrow">{E(intro)}</span><h2 class="h-lg">{E(title)}</h2>{chips(secs)}{sec_dishes(secs)}</div></section>'
C = hero("barra-taberna-casa-jose", "La carta.", "Tostas, raciones y platos de mantel. Precios en euros, IVA incluido.", "Casa José · Montoro", crumb="Carta")
C += '<div class="menu-nav"><ul><li><a href="#taberna">Taberna</a></li><li><a href="#restaurante-neo">Restaurante Neo</a></li><li><a href="vinos.html">Vinos</a></li></ul></div>'
C += '<section class="menu-intro"><div class="wrap"><h2>Carta de tapas, raciones y platos en Montoro</h2><p>Esta es la carta de Casa José, restaurante y taberna en Montoro (Córdoba). En la taberna encontrarás tostas, molletes, burgers y raciones para compartir; en el restaurante Neo, platos de huerta, pescados, carnes a la brasa y postres caseros. Trabajamos producto cordobés como el jamón ibérico de Los Pedroches, la presa ibérica y el lechón.</p></div></section>'
C += group("taberna", "Taberna Casa José", "Barra y raciones", TABERNA) + group("restaurante-neo", "Restaurante Neo", "Comedor", NEO)
C += '<section class="menu-group"><div class="wrap"><p class="menu-note">Si tienes alguna alergia o intolerancia, díselo a nuestro equipo antes de pedir. Los precios pueden variar y los platos de temporada cambian; la carta de vinos está en su <a class="link-arrow" href="vinos.html">propia página</a>.</p></div></section>' + cta("¿Mesa para hoy?", "Reserva online o llámanos.")
menu_ld = {"@context":"https://schema.org","@type":"Menu","name":"Carta de Casa José","url":SITE+"/carta.html","inLanguage":"es",
 "hasMenuSection":[{"@type":"MenuSection","name":t,"hasMenuItem":[{"@type":"MenuItem","name":n,**({"offers":{"@type":"Offer","price":re.sub(r"[^\d,]","",p.split("/")[-1]).replace(",","."),"priceCurrency":"EUR"}} if p and re.search(r"\d",p) else {})} for n,p,_ in items]} for t,items in TABERNA+NEO]}
page("carta.html", "Carta y precios · Tapas y platos en Montoro · Casa José", "Carta completa de Casa José en Montoro con precios: tostas, molletes, raciones, platos a la brasa, pescados, carnes ibéricas y postres caseros.", C, hero_img="barra-taberna-casa-jose-1600.webp", crumbs=[("Carta","carta.html")], extra_ld=menu_ld, wp=1)

# ---------------- VINOS
def slug(t): return re.sub(r"[^a-z]+","-",t.lower().translate(str.maketrans("áéíóúñ","aeioun"))).strip("-")
V = hero("bodega-vinos-guitarra", "Vinos.", "Generosos de Montilla-Moriles, blancos, Rioja, Ribera del Duero y bodegas de Cádiz.", "Bodega", crumb="Vinos")
V += '<div class="menu-nav"><ul>' + "".join(f'<li><a href="#{slug(t)}">{E(t.split(" · ")[0])}</a></li>' for t,_ in VINOS) + '</ul></div>'
V += '<section class="menu-intro"><div class="wrap"><h2>Carta de vinos en Montoro: Montilla-Moriles, Rioja y Ribera</h2><p>La bodega de Casa José reúne generosos de la denominación de origen cordobesa Montilla-Moriles —fino, amontillado, palo cortado, oloroso y Pedro Ximénez— que puedes pedir por copa, además de blancos, espumosos, Rioja, Ribera del Duero y vinos de Cádiz para acompañar la presa ibérica, el pulpo o las tapas de la taberna.</p></div></section>'
for t, ws in VINOS:
    V += f'<section class="menu-group" id="{slug(t)}"><div class="wrap"><h2 class="h-lg">{E(t)}</h2>' + "".join(f'<div class="wine"><h3>{E(n)}<span>{E(p)}</span></h3><p><strong>{E(u)}.</strong> {E(c)}</p></div>' for n,u,c,p in ws) + '</div></section>'
V += '<section class="menu-group"><div class="wrap"><p class="menu-note">Precios por botella, salvo los generosos de Montilla-Moriles, que son por copa. Consulta añadas disponibles al reservar.</p></div></section>' + cta("Maridaje con vistas", "Reserva y pide tu vino junto al ventanal.")
page("vinos.html", "Carta de vinos · Montilla-Moriles, Rioja y Ribera · Casa José", "Carta de vinos de Casa José, Montoro: generosos de Montilla-Moriles por copa, Rioja, Ribera del Duero, blancos, espumosos y vinos de Cádiz.", V, hero_img="bodega-vinos-guitarra-1600.webp", crumbs=[("Vinos","vinos.html")], wp=1)

# ---------------- GALERÍA
GAL = [("comedor-vistas-guadalquivir","Mesa con vistas al río y al campo en el restaurante Casa José de Montoro","vistas"),("mesa-ventanal-montoro","Mesa junto al ventanal con vistas a Montoro","comedor"),("mesa-sol-vistas-pueblo","Mesa al sol con las casas blancas de Montoro al fondo","vistas"),("vistas-montoro-ventanal","Casas blancas de Montoro vistas desde el ventanal","vistas"),("mural-historico-plaza-montoro","Mural histórico de la Plaza de España de Montoro","comedor"),("salon-restaurante-neo","Salón del restaurante Neo","comedor"),("comedor-acristalado","Comedor acristalado de Casa José","comedor"),("barra-taberna-casa-jose","Barra de la taberna","taberna"),("cerveceria-la-botica","Cervecería La Botica","taberna"),("bodega-vinos-guitarra","Bodega de vinos","bodega"),("corchos-botellas-bodega","Botellas en la bodega","bodega"),("montoro-puente-casas-blancas","Puente y casas blancas de Montoro","vistas")]
G = hero("mesa-sol-vistas-pueblo", "Galería.", "Salones, barra, bodega y las vistas que tienes desde la mesa.", "Casa José", crumb="Galería")
G += '<section class="section"><div class="wrap"><p class="lead" style="margin-bottom:2rem">Fotos del restaurante Casa José en Montoro: el comedor con vistas al Guadalquivir, la taberna, la cervecería La Botica y la bodega.</p><div class="filters" role="group" aria-label="Filtrar fotos">' + "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="todo" else "false"}">{v}</button>' for k,v in [("todo","Todas"),("comedor","Comedor"),("vistas","Vistas"),("taberna","Taberna"),("bodega","Bodega")]) + '</div><div class="gallery">'
for n, a, c in GAL:
    G += f'<figure data-cat="{c}"><button type="button" data-full="{img(n,1600)}" aria-label="Ampliar: {E(a)}">{pic(n,a,sizes="(max-width:800px) 100vw, 33vw")}</button><figcaption>{E(a)}</figcaption></figure>'
G += '</div></div></section><dialog class="lightbox" aria-label="Imagen ampliada"><img src="" alt=""><p></p><button class="lb-x" type="button" aria-label="Cerrar">×</button><button class="lb-p" type="button" aria-label="Anterior">‹</button><button class="lb-n" type="button" aria-label="Siguiente">›</button></dialog>' + cta("Ven a verlo", "Las fotos se quedan cortas: reserva y comprueba las vistas.")
page("galeria.html", "Galería de fotos · Casa José, Montoro", "Fotos del restaurante Casa José en Montoro: comedor con vistas al Guadalquivir, taberna, cervecería La Botica y bodega.", G, hero_img="mesa-sol-vistas-pueblo-1600.webp", crumbs=[("Galería","galeria.html")], wp=1)

# ---------------- CONTACTO
K = hero("mesa-ventanal-montoro", "Horario, reservas|y contacto.", "Reserva online, llámanos o escríbenos. Estamos en la Plaza de España de Montoro.", "Visítanos", crumb="Horario y contacto")
K += f'''<section class="section on-paper" id="horario"><div class="wrap contact-grid"><div><h2 class="h-lg">Plaza de España, 13</h2><p class="lead">{CP} Montoro, Córdoba</p>
<p class="lead js-status-box"><strong class="js-status">Consulta el horario completo</strong></p>{hours_table()}
<p><strong>Teléfono:</strong> <a href="tel:{TELI}">{TEL}</a><br><strong>Email:</strong> <a href="mailto:{MAIL}">{MAIL}</a></p>
<div class="btns"><a class="btn" href="{BOOK}" target="_blank" rel="noopener">Reservar mesa online</a><a class="btn alt" href="{MAPLINK}" target="_blank" rel="noopener">Cómo llegar</a></div>
<div class="social"><a href="{FB}" target="_blank" rel="noopener me">Facebook</a><a href="{IG}" target="_blank" rel="noopener me">Instagram</a></div>
<p class="muted" style="margin-top:1.4rem">Si venís en grupo, llámanos y organizamos la mesa. Los horarios pueden cambiar en festivos.</p></div>
{mapbox()}</div></section>
<section class="section on-paper" style="padding-top:0"><div class="wrap" style="max-width:760px"><h2 class="h-lg">Escríbenos</h2>
<form class="form" action="mailto:{MAIL}" method="post" enctype="text/plain" novalidate><div class="form-status" role="status" aria-live="polite" hidden></div>
<div class="row"><div><label for="n">Nombre *</label><input id="n" name="nombre" autocomplete="name" required></div><div><label for="e">Correo electrónico *</label><input id="e" name="email" type="email" autocomplete="email" required></div></div>
<div><label for="t">Teléfono</label><input id="t" name="telefono" type="tel" autocomplete="tel"></div>
<div><label for="m">Mensaje *</label><textarea id="m" name="mensaje" required></textarea></div>
<div class="hp" aria-hidden="true"><label>No rellenar<input name="web" tabindex="-1" autocomplete="off"></label></div>
<label class="check"><input type="checkbox" name="privacidad" required> <span>He leído y acepto la <a href="politica-privacidad.html">política de privacidad</a>. *</span></label>
<div><button class="btn" type="submit">Enviar mensaje</button></div></form></div></section>'''
page("contacto.html", "Horario, reservas y cómo llegar · Casa José, Montoro", "Horario de Casa José, reservas y cómo llegar: Plaza de España 13, Montoro (Córdoba). Teléfono 957 16 22 32, reserva online y mapa.", K, hero_img="mesa-ventanal-montoro-1600.webp", crumbs=[("Horario y contacto","contacto.html")], wp=1)

# ---------------- LEGALES
def legal(file, title, desc, inner, crumb):
    b = f'<section class="legal on-paper"><div class="wrap prose"><h1>{title}</h1>{inner}<p class="muted">Última actualización: 30 de noviembre de 2026.</p></div></section>'
    page(file, title + " · Casa José", desc, b, crumbs=[(crumb, file)], wp=1)
TIT = pend("razón social o nombre del titular"); NIF = pend("NIF/CIF"); DOM = pend("domicilio social")
legal("aviso-legal.html","Aviso legal","Aviso legal de Casa José, Montoro: titular, condiciones de uso y propiedad intelectual.",f'''
<h2>1. Datos del titular</h2><p>En cumplimiento de la Ley 34/2002 (LSSI-CE), se informa de que este sitio web pertenece a:</p>
<ul><li>Titular: {TIT}</li><li>Nombre comercial: Casa José</li><li>NIF/CIF: {NIF}</li><li>Domicilio: {ADDR}, {CP} {CITY}</li><li>Teléfono: <a href="tel:{TELI}">{TEL}</a></li><li>Correo electrónico: <a href="mailto:{MAIL}">{MAIL}</a></li><li>Inscripción registral (si procede): {pend("datos del Registro Mercantil")}</li></ul>
<h2>2. Objeto y condiciones de uso</h2><p>Este sitio ofrece información sobre el restaurante, su carta y su contacto. El acceso es gratuito y supone aceptar este aviso legal. El usuario se compromete a hacer un uso lícito del sitio.</p>
<h2>3. Precios e información</h2><p>La carta y los precios son orientativos, incluyen IVA y pueden cambiar sin previo aviso. Los platos de temporada pueden no estar disponibles.</p>
<h2>4. Propiedad intelectual</h2><p>Los textos, fotografías, diseño y logotipos son propiedad del titular o se usan con autorización. No se pueden reproducir sin permiso por escrito.</p>
<h2>5. Enlaces externos</h2><p>Este sitio enlaza a servicios de terceros (reservas en Qamarero, Google Maps, Facebook e Instagram) sobre cuyo contenido no tenemos control.</p>
<h2>6. Responsabilidad</h2><p>Hacemos lo posible por mantener la información actualizada, pero no garantizamos la ausencia de errores ni la disponibilidad continua del sitio.</p>
<h2>7. Legislación y jurisdicción</h2><p>Este aviso se rige por la legislación española. Para cualquier controversia, las partes se someten a los juzgados y tribunales que correspondan conforme a derecho.</p>''',"Aviso legal")
legal("politica-privacidad.html","Política de privacidad","Política de privacidad de Casa José: cómo tratamos tus datos personales conforme al RGPD y la LOPDGDD.",f'''
<h2>1. Responsable del tratamiento</h2><ul><li>Responsable: {TIT} (Casa José)</li><li>NIF/CIF: {NIF}</li><li>Dirección: {ADDR}, {CP} {CITY}</li><li>Correo: <a href="mailto:{MAIL}">{MAIL}</a></li></ul>
<h2>2. Qué datos tratamos y para qué</h2><table><tr><th>Finalidad</th><th>Datos</th><th>Base jurídica</th><th>Conservación</th></tr>
<tr><td>Responder a mensajes del formulario o del correo</td><td>Nombre, correo, teléfono y mensaje</td><td>Consentimiento (art. 6.1.a RGPD)</td><td>El tiempo necesario para atender la consulta</td></tr>
<tr><td>Gestionar reservas</td><td>Nombre, contacto, fecha y comensales</td><td>Ejecución de la reserva (art. 6.1.b)</td><td>Hasta la fecha de la reserva y los plazos legales</td></tr></table>
<h2>3. Destinatarios</h2><p>No cedemos tus datos salvo obligación legal. Usamos proveedores que actúan como encargados: la plataforma de reservas <strong>Qamarero</strong>, el alojamiento web {pend("proveedor de hosting")} y el servicio de correo (Google).</p>
<h2>4. Derechos</h2><p>Puedes ejercer los derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a <a href="mailto:{MAIL}">{MAIL}</a>, con copia de tu documento de identidad. Si no estás conforme, puedes reclamar ante la <a href="https://www.aepd.es" rel="noopener" target="_blank">Agencia Española de Protección de Datos</a>.</p>
<h2>5. Seguridad</h2><p>Aplicamos medidas técnicas y organizativas razonables para proteger tus datos.</p>
<h2>6. Menores</h2><p>Este sitio no está dirigido a menores de 14 años; si eres menor, necesitas el consentimiento de tus padres o tutores.</p>''',"Política de privacidad")
legal("politica-cookies.html","Política de cookies","Política de cookies de Casa José: qué almacenamiento usamos y cómo gestionarlo.",f'''
<p>Este sitio usa el mínimo imprescindible. No empleamos cookies de publicidad ni de analítica.</p>
<table><tr><th>Nombre</th><th>Tipo</th><th>Finalidad</th><th>Duración</th></tr>
<tr><td>cj-consent (almacenamiento local)</td><td>Técnica, propia</td><td>Recordar tu elección sobre cookies</td><td>Hasta que la borres</td></tr>
<tr><td>Google Maps (terceros)</td><td>De terceros, solo con consentimiento</td><td>Mostrar el mapa en la página de contacto. Google puede instalar sus propias cookies.</td><td>Según Google</td></tr></table>
<p>El mapa solo se carga si lo aceptas en el aviso de cookies o pulsas «Cargar mapa». Puedes cambiar tu elección en cualquier momento con el botón «Configurar cookies» del pie de página, o borrando los datos del sitio en tu navegador.</p>
<p>Más información en la <a href="https://policies.google.com/technologies/cookies?hl=es" rel="noopener" target="_blank">política de cookies de Google</a> y en la <a href="politica-privacidad.html">política de privacidad</a>.</p>
<p><button class="btn alt" type="button" data-cookies>Configurar cookies</button></p>''',"Política de cookies")
legal("accesibilidad.html","Declaración de accesibilidad","Declaración de accesibilidad web de Casa José, Montoro.",f'''
<p>Casa José quiere que su web pueda usarla cualquier persona. Hemos trabajado siguiendo las pautas WCAG 2.1 de nivel AA.</p>
<h2>Medidas incorporadas</h2><ul><li>Navegación completa con teclado y enlace «Saltar al contenido».</li><li>Foco visible, contraste suficiente y texto escalable.</li><li>Estructura semántica de encabezados, regiones y formularios con etiquetas.</li><li>Textos alternativos en las imágenes informativas.</li><li>Las animaciones se desactivan si tu sistema pide «reducir movimiento».</li></ul>
<h2>En el local</h2><p>Según el portal de turismo accesible TUR4all, el establecimiento dispone de aseos adaptados y de opciones para personas con intolerancias alimentarias. {pend("confirmar con el establecimiento acceso, rampas y aseos")}</p>
<h2>Contacto</h2><p>Si encuentras alguna barrera, escríbenos a <a href="mailto:{MAIL}">{MAIL}</a> o llama al <a href="tel:{TELI}">{TEL}</a> e intentaremos solucionarla.</p>''',"Accesibilidad")
SM = [("index.html","Inicio","Presentación de Casa José"),("el-restaurante.html","El restaurante","Taberna, Neo y La Botica"),("carta.html","Carta","Tostas, raciones y platos"),("vinos.html","Vinos","Montilla-Moriles, Rioja, Ribera…"),("galeria.html","Galería","Fotos del local y las vistas"),("contacto.html","Contacto y reservas","Mapa, teléfono y formulario"),("aviso-legal.html","Aviso legal",""),("politica-privacidad.html","Política de privacidad",""),("politica-cookies.html","Política de cookies",""),("accesibilidad.html","Accesibilidad","")]
legal("mapa-web.html","Mapa web","Mapa del sitio web de Casa José: todas las páginas en un solo lugar.",'<nav class="sitemap-list" aria-label="Mapa web">' + "".join(f'<a href="{h}">{t}<span>{s}</span></a>' for h,t,s in SM) + '</nav>',"Mapa web")
E404 = f'<section class="e404"><div><div class="num" aria-hidden="true">404</div><h1 class="h-lg">Esta mesa no existe.</h1><p class="lead" style="margin-inline:auto">La página que buscas no está o ha cambiado de sitio.</p><div class="btns" style="justify-content:center"><a class="btn" href="index.html">Volver al inicio</a><a class="btn alt" href="carta.html">Ver la carta</a></div></div></section>'
page("404.html","Página no encontrada · Casa José","La página que buscas no existe. Vuelve al inicio de Casa José, Montoro.",E404,robots="noindex,follow")

# ------------------------------------------------------------------ ESCRITURA
os.makedirs(ROOT + "/wordpress/paginas", exist_ok=True)
for k, v in PAGES.items():
    if k.startswith("__wp__"):
        open(f"{ROOT}/wordpress/paginas/{k[6:]}", "w", encoding="utf-8").write(v)
    else:
        open(f"{ROOT}/{k}", "w", encoding="utf-8").write(v)
PUB = [f for f, *_ in SM]
open(ROOT + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}/{'' if f=='index.html' else f}</loc><lastmod>2026-11-30</lastmod><priority>{'1.0' if f=='index.html' else '0.7' if f in ('carta.html','vinos.html','contacto.html','el-restaurante.html') else '0.3'}</priority></url>\n" for f in PUB) + "</urlset>\n")
open(ROOT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open(ROOT + "/manifest.webmanifest", "w").write(json.dumps({"name":"Casa José · Montoro","short_name":"Casa José","start_url":"index.html","display":"standalone","background_color":"#0d0d0c","theme_color":"#0d0d0c","lang":"es","icons":[{"src":"assets/img/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"assets/img/icon-512.png","sizes":"512x512","type":"image/png"}]}, ensure_ascii=False, indent=1))
open(ROOT + "/.nojekyll", "w").write("")
print("OK", SITE, len([k for k in PAGES if not k.startswith("__")]), "páginas")
