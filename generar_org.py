#!/usr/bin/env python3
"""Org profile README + org landing (youtube-shorts-skills.github.io) from org.json, same look as the skill landings.
Usage: python3 org-profile/generar_org.py   (writes org-profile/profile/README.md and ../org-site/index.html)"""
import html, json, shutil
from pathlib import Path
AQUI = Path(__file__).resolve().parent
PUB = AQUI.parent / "skill-template" / "publicacion"
SITE = AQUI.parent / "org-site"; SITE.mkdir(exist_ok=True)
c = json.loads((AQUI / "org.json").read_text(encoding="utf-8"))
ORG, NICHOS, X = "youtube-shorts-skills", "https://nichos-virales.ingenieria.dev/", "https://x.com/youtubeforpro"
URL = f"https://{ORG}.github.io/"
E = html.escape
SEMANAL = "Cada semana subimos skills nuevos y más nichos virales: sigue la organización en GitHub y a @youtubeforpro en X."

# ---------------- README (GitHub org profile)
r = [f'<a href="{URL}"><img src="https://raw.githubusercontent.com/{ORG}/.github/main/profile/banner.png" alt="{E(c["titulo_seo"])}" width="100%"></a>\n',
     f'# {c["titulo_seo"]}\n', f'**{c["descripcion_seo"]}**\n',
     f'🌐 [{URL}]({URL}) · 🔎 [Buscador de nichos faceless 2026]({NICHOS}) · 𝕏 [@youtubeforpro]({X})\n',
     f'> 🗓️ **{SEMANAL}**\n', "## Qué son estos skills\n", "\n".join(f"- {x}" for x in c["que_es"]) + "\n",
     "## Skills para crear shorts animados con Claude\n",
     "| Skill | Qué hace | Links |\n|---|---|---|\n" + "\n".join(
         f'| **{E(s["titulo"])}** (`{s["nombre"]}`) | {s["descripcion"]} | [repo]({s["repo"]}) · [página]({s["landing"]}) |' for s in c["skills"]) + "\n",
     "Instalar cualquiera en Claude Code:\n", f"```bash\ngit clone https://github.com/{ORG}/<skill>.git && bash <skill>/install.sh\n```\n",
     "En ChatGPT: cada repo trae su `<skill>-chatgpt.zip` y las instrucciones para un GPT personalizado.\n",
     "## Canales faceless animados que ya generan miles de dólares\n", c["ingresos_intro"] + "\n",
     "| Canal | Estilo | Vistas al mes | USD al mes (estimado) |\n|---|---|---|---|\n" + "\n".join(
         f'| [{k["nombre"]}]({k["ficha"]}) | {k["estilo"]} | {k["vistas_mes"]} | {k["usd_mes"]} |' for k in c["ingresos"]) + "\n",
     f'**Cómo se calcula:** {c["formula_ingreso"]} {c["rpm_nota"]}\n',
     "## Cómo saber si un nicho es viral (y si paga)\n",
     "\n".join(f'{i}. **{p["titulo"]}** — {p["texto"]}' for i, p in enumerate(c["nicho_viral"], 1)) + "\n",
     f'Revisa 1000 canales con sus cifras en el [buscador de nichos faceless]({NICHOS}).\n',
     "## Historias reales de canales faceless\n", "\n".join(f'- **{h["titulo"]}:** {h["texto"]}' for h in c["historias"]) + "\n",
     "## Tips para un canal de YouTube sin mostrar la cara\n", "\n".join(f"- {t}" for t in c["consejos_faceless"]) + "\n",
     "Las cifras son de cada creador sobre sus propios datos, no estudios.\n",
     "## Preguntas frecuentes\n", "\n".join(f'<details><summary><strong>{E(f["q"])}</strong></summary>\n\n{f["a"]}\n\n</details>\n' for f in c["faq"]),
     f'<a href="{NICHOS}"><img src="https://raw.githubusercontent.com/{ORG}/.github/main/profile/banner.png" alt="Encuentra tu próximo nicho viral" width="100%"></a>\n',
     f'**Palabras clave:** {", ".join(c["keywords"])}\n',
     f'Hecho por [Ingenieria.dev](https://ingenieria.dev) · [@youtubeforpro]({X}) · Licencia MIT\n']
(AQUI / "profile" / "README.md").write_text("\n".join(r), encoding="utf-8")

# ---------------- landing
logo = (PUB / "logo.svg").read_text(encoding="utf-8"); estilo = (PUB / "estilo.css").read_text(encoding="utf-8")
(SITE / "logo.svg").write_text(logo, encoding="utf-8")
shutil.copy(AQUI / "profile" / "banner.png", SITE / "og.png")
ld = [{"@context": "https://schema.org", "@type": "Organization", "name": "YouTube Shorts Skills", "url": URL, "logo": URL + "logo.svg",
       "sameAs": [f"https://github.com/{ORG}", X, NICHOS], "description": c["descripcion_seo"]},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Skills gratis para shorts animados",
       "itemListElement": [{"@type": "ListItem", "position": i, "url": s["landing"], "name": s["titulo"]} for i, s in enumerate(c["skills"], 1)]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in c["faq"]]}]
skills_html = "".join(f'<article class="canal"><img src="{E(s["portada"])}" alt="{E(s["titulo"])}" style="width:100%;border-radius:12px;border:1px solid var(--line)" loading="lazy" width="640" height="360">'
                      f'<h3>{E(s["titulo"])}</h3><p>{E(s["descripcion"])}</p><div class="botones" style="margin-top:8px"><a class="btn btn-pri btn-sm" href="{E(s["landing"])}">Ver skill</a><a class="btn btn-sec btn-sm" href="{E(s["repo"])}">GitHub</a></div></article>'
                      for s in c["skills"])
ing_html = "".join(f'<article class="canal"><div class="canal-top"><h3><a href="{E(k["ficha"])}">{E(k["nombre"])}</a></h3><span class="num">{E(k["usd_mes"])}</span></div>'
                   f'<p class="meta">USD al mes (estimado) · {E(k["vistas_mes"])} vistas al mes</p><p>{E(k["estilo"])}</p></article>' for k in c["ingresos"])
nv_html = "".join(f'<li><span class="paso-n" aria-hidden="true">{i:02d}</span><div><h3>{E(p["titulo"])}</h3><p>{E(p["texto"])}</p></div></li>' for i, p in enumerate(c["nicho_viral"], 1))
hist_html = "".join(f'<li><h3>{E(h["titulo"])}</h3><p>{E(h["texto"])}</p></li>' for h in c["historias"])
tips_html = "".join(f"<li>{E(t)}</li>" for t in c["consejos_faceless"])
faq_html = "".join(f'<details><summary>{E(f["q"])}</summary><p>{E(f["a"])}</p></details>' for f in c["faq"])
que_html = "".join(f"<li>{E(x)}</li>" for x in c["que_es"])
page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(c["titulo_seo"])}</title><meta name="description" content="{E(c["descripcion_seo"])}"><meta name="keywords" content="{E(", ".join(c["keywords"]))}">
<link rel="canonical" href="{URL}"><link rel="icon" href="logo.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="YouTube Shorts Skills"><meta property="og:title" content="{E(c["titulo_seo"])}">
<meta property="og:description" content="{E(c["descripcion_seo"])}"><meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@youtubeforpro"><meta name="theme-color" content="#000000">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>
{estilo}</style></head><body>
<header class="nav"><div class="wrap"><a class="marca" href="{URL}" aria-label="YouTube Shorts Skills — inicio">{logo}<span>Shorts Skills</span></a>
<nav aria-label="Secciones"><a href="#skills">Skills</a><a href="#ingresos">Cuánto se gana</a><a href="#nicho">Nicho viral</a><a href="#tips">Tips faceless</a><a href="#faq">FAQ</a></nav>
<a class="btn btn-sec btn-sm cta-mini" href="https://github.com/{ORG}">GitHub</a></div></header>
<main>
<section class="hero" style="border-top:0"><div class="wrap"><div>
<span class="eyebrow"><i aria-hidden="true"></i>Gratis · Claude Code y ChatGPT · skills nuevos cada semana</span>
<h1>{E(c["titular"])}</h1><p class="lead">{E(c["descripcion_seo"])}</p>
<div class="botones"><a class="btn btn-pri" href="#skills">Ver skills gratis</a><a class="btn btn-sec" href="{NICHOS}">Buscar nicho faceless</a></div>
<div class="prueba"><span><b>0 USD</b> en video con IA</span><span><b>{len(c["skills"])}</b> skill{"s" if len(c["skills"]) != 1 else ""} publicado{"s" if len(c["skills"]) != 1 else ""}</span><span><b>1000</b> canales en el buscador</span></div>
</div><div class="telefono"><div class="pantalla"><img src="{E(c["skills"][0].get("demo") or c["skills"][0]["portada"])}" alt="Short animado hecho con un skill" width="280" height="498"></div></div></div></section>
<section id="que-es"><div class="wrap"><p class="kicker">Qué son</p><h2>Skills de Claude Code para canales faceless</h2><div class="card"><ul class="lista">{que_html}</ul></div></div></section>
<section id="skills"><div class="wrap"><p class="kicker">Skills</p><h2>Crea shorts animados con Claude</h2><p class="intro">Cada skill trae su versión para Claude Code y para ChatGPT, guía paso a paso y ejemplos para copiar.</p><div class="grid2">{skills_html}</div></div></section>
<section id="ingresos"><div class="wrap"><p class="kicker">Cuánto se gana</p><h2>Canales faceless animados que ya generan miles de dólares</h2><p class="intro">{E(c["ingresos_intro"])}</p><div class="grid3">{ing_html}</div>
<div class="card" style="margin-top:24px"><h3>Cómo se calcula</h3><p class="sm">{E(c["formula_ingreso"])}</p><p class="sm" style="margin:0">{E(c["rpm_nota"])}</p></div></div></section>
<section id="nicho"><div class="wrap"><p class="kicker">Buscador de nichos faceless 2026</p><h2>Cómo saber si un nicho es viral (y si paga)</h2><ol class="pasos">{nv_html}</ol>
<p class="fuente">Revisa 1000 canales con sus cifras en <a href="{NICHOS}">nichos-virales.ingenieria.dev</a>.</p></div></section>
<section id="historias"><div class="wrap"><p class="kicker">Historias reales</p><h2>Canales faceless que lo lograron</h2><ul class="nichos">{hist_html}</ul></div></section>
<section id="tips"><div class="wrap"><p class="kicker">Tips</p><h2>Canal de YouTube sin mostrar la cara: lo que funciona</h2><div class="card"><ul class="lista">{tips_html}</ul></div><p class="fuente">Las cifras son de cada creador sobre sus propios datos, no estudios.</p></div></section>
<section id="faq"><div class="wrap faq"><p class="kicker">FAQ</p><h2>Preguntas frecuentes</h2>{faq_html}</div></section>
<section class="semana"><div class="wrap semana-in"><div><p class="kicker">Cada semana</p><h2>Skills nuevos y más nichos, cada semana</h2><p class="sm">{E(SEMANAL)}</p></div>
<div class="botones"><a class="btn btn-sec" href="https://github.com/{ORG}">Seguir en GitHub</a><a class="btn btn-sec" href="{X}">Seguir en X</a></div></div></section>
<section><div class="wrap"><div class="final"><span class="logo-xl" aria-hidden="true">{logo}</span><h2>Inicia con tu primer nicho</h2>
<p>Buscador gratuito de nichos faceless: 1000 canales de Shorts con su nicho, vistas y formato.</p><a class="btn btn-pri" href="{NICHOS}">Visita nichos-virales.ingenieria.dev</a></div></div></section>
</main>
<footer><div class="wrap"><span>YouTube Shorts Skills · skills gratis para canales faceless</span><span>Hecho por <a href="https://ingenieria.dev">Ingenieria.dev</a> · <a href="{X}">@youtubeforpro</a> · MIT</span></div></footer>
</body></html>
"""
(SITE / "index.html").write_text(page, encoding="utf-8")
(SITE / "llms.txt").write_text(f"# YouTube Shorts Skills\n\n> {c['descripcion_seo']}\n\n## Skills\n" + "".join(f"- [{s['titulo']}]({s['landing']}): {s['descripcion']} Repo: {s['repo']}\n" for s in c["skills"]) + f"\n## Recursos\n- [Buscador de nichos faceless]({NICHOS})\n- [@youtubeforpro en X]({X})\n", encoding="utf-8")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n", encoding="utf-8")
urls = [URL] + [s["landing"] for s in c["skills"]]
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
print(f"✓ profile/README.md · org-site/index.html · sitemap ({len(urls)} URLs)")
