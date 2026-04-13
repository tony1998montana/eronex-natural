#!/usr/bin/env python3
"""Transform the original mirrored index.html into a clean local copy:
- strip all <script> tags (removes obfuscated tracking / everad pixels)
- rewrite everad CDN URLs to local /assets/
- add a working order form (simple GET to /gracias.html)
- append SEO cluster with links to 15 subpages
"""
import re, pathlib

SRC = pathlib.Path("/home/skip/Eronex/2-mx-590.eronex-remedy.com/index.html")
OUT = pathlib.Path("/home/skip/Eronex/site/index.html")

html = SRC.read_text(encoding="utf-8")

# 1. Remove all <script>...</script> blocks
html = re.sub(r"<script[\s\S]*?</script>", "", html, flags=re.I)
# remove preconnect to everad
html = re.sub(r'<link[^>]*rel=["\']?preconnect["\']?[^>]*everad[^>]*>', '', html, flags=re.I)

# 2. Rewrite asset URLs: everad CDN → local
CDN = r"(https?:)?//everad-commander-prod\.b-cdn\.net/26265_e1d47920-ed8e-4ca0-9fca-a148704c19e9"
html = re.sub(CDN + r"/img/", "/assets/img/", html)
html = re.sub(CDN + r"/css/style\.min\.css", "/assets/css/style.min.css", html)
html = re.sub(CDN + r"/favicon\.ico", "/assets/favicon.ico", html)
html = re.sub(CDN + r"/?", "/assets/", html)
# any remaining references to everad → local
html = re.sub(r"(https?:)?//everad-commander-prod\.b-cdn\.net[^\"')\s]*", "/assets/", html)

# 3. Replace popup-triggering buttons (ever-popup-btn) with anchors to #pedido
html = re.sub(r'class="([^"]*)ever-popup-btn([^"]*)"', r'class="\1\2" onclick="document.getElementById(\'pedido\').scrollIntoView({behavior:\'smooth\'})"', html)

# 4. Inject order form + SEO cluster + extra styles before </body>
PAGES = [
    ("eronex-para-que-sirve","Eronex para qué sirve"),
    ("eronex-naturista","Eronex naturista"),
    ("eronex-mercado-libre","Eronex en Mercado Libre"),
    ("eronex-farmacias-similares","Eronex en Farmacias Similares"),
    ("problemas-para-orinar-hombres","Problemas para orinar en hombres"),
    ("tratamiento-natural-prostata","Tratamiento natural para la próstata"),
    ("remedios-orinar-frecuentemente","Remedios para orinar frecuentemente"),
    ("suplemento-prostata","Suplemento para la próstata"),
    ("desinflamar-prostata-rapido","Cómo desinflamar la próstata rápidamente"),
    ("prostata-agrandada-tratamiento-natural","Próstata agrandada tratamiento natural"),
    ("pastillas-prostata-farmacias","Pastillas para la próstata en farmacias"),
    ("orinar-muchas-veces-noche","Necesidad de orinar muchas veces en la noche"),
    ("dolor-al-orinar-hombres","Dolor al orinar en hombres"),
    ("hiperplasia-prostatica-benigna-remedios","Hiperplasia prostática benigna remedios"),
    ("salud-urinaria-masculina","Salud urinaria masculina"),
]
seo_links = "".join(f'<li><a href="/{s}.html">{t}</a></li>' for s, t in PAGES)

INJECT = f"""
<style>
#pedido{{background:linear-gradient(135deg,#0b6e4f,#13a375);color:#fff;padding:3rem 1rem;margin-top:2rem}}
#pedido .wrap{{max-width:640px;margin:0 auto;background:#fff;color:#1f2937;padding:2rem;border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.15)}}
#pedido h2{{margin-top:0;color:#0b3d2e}}
#pedido label{{display:block;margin:.6rem 0 .3rem;font-weight:600}}
#pedido input,#pedido select{{width:100%;padding:.8rem;border:1px solid #d1d5db;border-radius:6px;font-size:1rem}}
#pedido button{{width:100%;margin-top:1rem;background:#ffb02e;color:#1f2937;padding:1rem;border:none;border-radius:8px;font-weight:700;font-size:1.05rem;cursor:pointer}}
#pedido button:hover{{background:#ffc14d}}
.seo-cluster{{background:#f0fdf4;padding:3rem 1rem}}
.seo-cluster .inner{{max-width:1140px;margin:0 auto}}
.seo-cluster h2{{color:#0b3d2e;text-align:center;margin:0 0 1.4rem}}
.seo-cluster ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:.6rem;list-style:none;padding:0;margin:0}}
.seo-cluster li{{background:#fff;padding:.7rem 1rem;border-radius:6px;border-left:3px solid #0b6e4f}}
.seo-cluster a{{color:#0b6e4f;text-decoration:none;font-weight:600}}
.seo-cluster a:hover{{text-decoration:underline}}
.site-footer{{background:#0b3d2e;color:#cbd5e1;padding:2rem 1rem;font-size:.9rem;text-align:center}}
.site-footer a{{color:#a7f3d0}}
</style>
<section id="pedido">
  <div class="wrap">
    <h2>Realiza tu pedido de Eronex</h2>
    <p>Déjanos tus datos y un asesor te contactará para confirmar la entrega.</p>
    <form action="/gracias.html" method="get" onsubmit="return(this.name.value.trim().length>=2&&/^[0-9 +()-]{{7,20}}$/.test(this.phone.value))||(alert('Revisa tu nombre y teléfono'),false)">
      <label for="fname">Nombre completo</label>
      <input id="fname" name="name" required minlength="2" placeholder="Tu nombre">
      <label for="fphone">Teléfono</label>
      <input id="fphone" name="phone" type="tel" required placeholder="Ej. 55 1234 5678">
      <label for="fqty">Presentación</label>
      <select id="fqty" name="qty">
        <option value="1">1 frasco · $690 MXN</option>
        <option value="2">2 frascos · $1240 MXN (ahorra 10%)</option>
        <option value="3">3 frascos · $1720 MXN (ahorra 17%)</option>
      </select>
      <button type="submit">Enviar pedido</button>
    </form>
  </div>
</section>
<section class="seo-cluster">
  <div class="inner">
    <h2>Guías completas sobre salud prostática</h2>
    <ul>{seo_links}</ul>
  </div>
</section>
<footer class="site-footer">
  <p>© 2026 Eronex · Información con fines educativos · Consulta siempre a un profesional de la salud.</p>
  <p><a href="/sitemap.xml">Sitemap</a> · <a href="/robots.txt">robots.txt</a></p>
</footer>
"""

html = html.replace("</body>", INJECT + "\n</body>")

# SEO meta
seo_meta = '<meta name="robots" content="index,follow">\n<link rel="canonical" href="https://eronex-natural.pages.dev/">\n'
html = html.replace("</head>", seo_meta + "</head>", 1)

OUT.write_text(html, encoding="utf-8")
print(f"wrote {OUT} ({len(html)} bytes)")
