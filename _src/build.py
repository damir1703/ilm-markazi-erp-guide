"""Сборка сайта инструкций ERP: content/*.py (тексты RU/UZ) → index.html, guide/<отдел>.html, slides/<отдел>.html.

Разметка в текстах: [[Кнопка]] — подпись из интерфейса ERP, **жирный**, `код`.
Запуск: python3 build.py [папка_вывода]  (по умолчанию ./site)."""
import html
import importlib
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content.common import ERP, DEPT_ORDER, ICONS, SITE  # noqa: E402

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "site"))
V = "20261122"   # версия статики — сброс кэша браузера
# скриншоты: рядом с генератором (img/) или уже в папке сайта (когда собираем из _src в опубликованной ветке)
IMG = os.path.join(HERE, "img") if os.path.isdir(os.path.join(HERE, "img")) else os.path.join(OUT, "img")


def esc(s):
    return html.escape(str(s or ""), quote=True)


def md(s):
    s = esc(s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="ui">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def plain(s):
    s = re.sub(r"\[\[(.+?)\]\]", r"«\1»", str(s or ""))
    return re.sub(r"\*\*|`", "", s)


def bi(d, f=md, tag="span"):
    """Двуязычный фрагмент: два элемента, CSS показывает один."""
    if isinstance(d, str):
        return f(d)
    return f'<{tag} data-l="ru">{f(d.get("ru", ""))}</{tag}><{tag} data-l="uz">{f(d.get("uz", ""))}</{tag}>'


def icon(name, size=None):
    p = ICONS.get(name, ICONS["dot"])
    sz = f' width="{size}" height="{size}"' if size else ""
    return f'<svg viewBox="0 0 24 24"{sz} fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'


def link_of(x):
    if not x:
        return ""
    return x if x.startswith("http") else ERP + ("/#" + x if not x.startswith("/") else x)


def open_btn(x, small=True, label=None):
    if not x:
        return ""
    lab = label or {"ru": "Открыть в ERP", "uz": "ERP'da ochish"}
    return f'<a class="btn {"sm" if small else ""}" href="{esc(link_of(x))}" target="_blank" rel="noopener">{icon("external")}{bi(lab)}</a>'


def head(title, depth, extra_css="", deck=False):
    up = "../" * depth
    t_ru, t_uz = (title["ru"], title["uz"]) if isinstance(title, dict) else (title, title)
    return f"""<!doctype html>
<html lang="ru" data-title-ru="{esc(t_ru)}" data-title-uz="{esc(t_uz)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(t_ru)}</title>
<meta name="description" content="{esc(SITE['desc']['ru'])}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%232A35E0'/%3E%3Ctext x='32' y='41' font-family='Arial' font-weight='700' font-size='24' fill='white' text-anchor='middle'%3EIM%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{up}assets/style.css?v={V}">{extra_css}
<script src="{up}assets/app.js?v={V}"></script>
</head>
<body{' class="deck"' if deck else ''}>"""


def topbar(depth, crumbs=None, right=""):
    up = "../" * depth
    cr = ""
    if crumbs:
        cr = '<span class="crumb"><span style="color:var(--t3);flex:none">/</span>' + crumbs + '</span>'
    return f"""<header class="top"><div class="top-in">
<a class="brand" href="{up}index.html"><span class="logo">IM</span><span class="brand-txt">Ilm Markazi ERP<small>{bi({"ru": "Инструкции для отделов", "uz": "Bo'limlar uchun yo'riqnomalar"})}</small></span></a>
{cr}<span class="sp"></span>{right}
<div class="seg" role="group" aria-label="Til / Язык"><button data-set-lang="uz">O'z</button><button data-set-lang="ru">Рус</button></div>
<button class="icon-btn" data-theme-btn></button>
</div></header>"""


FOOT = """<footer class="wrap foot">{t}</footer>"""


def foot():
    return FOOT.format(t=bi(SITE["foot"]))


# ------------------------------------------------------------------ страница инструкции

def render_part(p, rid):
    out = [f'<section class="part" id="{rid}-{p["id"]}"><h3>{bi(p["title"])}</h3>']
    if p.get("intro"):
        out.append(f'<p>{bi(p["intro"])}</p>')
    if p.get("steps"):
        out.append('<ol class="steps">')
        for s in p["steps"]:
            sub = ""
            if s.get("sub"):
                sub = "<ul>" + "".join(f"<li>{bi(x)}</li>" for x in s["sub"]) + "</ul>"
            out.append(f'<li><div class="tx"><p>{bi(s)}</p>{sub}{open_btn(s.get("link"), label=s.get("link_label"))}</div></li>')
        out.append("</ol>")
    if p.get("pages"):
        out.append('<div class="tbl"><table class="pages"><thead><tr>'
                   f'<th>{bi({"ru": "Страница", "uz": "Sahifa"})}</th><th>{bi({"ru": "Зачем", "uz": "Nima uchun"})}</th><th></th></tr></thead><tbody>')
        for view, lab, what in p["pages"]:
            a = f'<a href="{esc(link_of(view))}" target="_blank" rel="noopener">{bi({"ru": "Открыть", "uz": "Ochish"})} ↗</a>' if view else ""
            out.append(f"<tr><td>{bi(lab)}</td><td>{bi(what)}</td><td>{a}</td></tr>")
        out.append("</tbody></table></div>")
    if p.get("check"):
        out.append('<ul class="check">' + "".join(f"<li><span>{bi(c)}</span></li>" for c in p["check"]) + "</ul>")
    for sh in p.get("shots", []):
        out.append(shot(sh))
    if p.get("note"):
        kind = p["note"].get("kind", "")
        ic = {"warn": "alert", "ok": "check"}.get(kind, "info")
        out.append(f'<div class="note {kind}">{icon(ic)}<div>{bi(p["note"]["text"])}</div></div>')
    out.append("</section>")
    return "\n".join(out)


def img_tag(src, up="../", eager=False, alt=""):
    """Скриншот на языке страницы: img/<src>.ru.webp и .uz.webp — показывается один по выбранному языку."""
    lz = "eager" if eager else "lazy"
    if os.path.exists(os.path.join(IMG, f"{src}.ru.webp")):
        return "".join(f'<img data-l="{lg}" loading="{lz}" src="{up}img/{esc(src)}.{lg}.webp" alt="{esc(alt)}">' for lg in ("ru", "uz")
                       if os.path.exists(os.path.join(IMG, f"{src}.{lg}.webp")))
    return ""   # скриншота нет — блок не выводим


def shot(sh, depth=1):
    cls = "shot phone" if sh.get("phone") else "shot"
    cap = f"<figcaption>{bi(sh['cap'])}</figcaption>" if sh.get("cap") else ""
    alt = plain(sh.get("cap", {}).get("ru", "")) if isinstance(sh.get("cap"), dict) else ""
    im = img_tag(sh["src"], "../" * depth, alt=alt)
    return f'<figure class="{cls}">{im}{cap}</figure>' if im else ""


def guide(dept):
    did = dept["id"]
    toc, opts, body = [], [], []
    for r in dept["roles"]:
        rid = r["id"]
        toc.append(f'<b>{bi(r["title"])}</b>')
        opts.append(f'<option value="{rid}">{esc(plain(r["title"]["ru"]))} · {esc(plain(r["title"]["uz"]))}</option>')
        toc.append(f'<a href="#{rid}">{bi({"ru": "Кто это и что делает", "uz": "Kim va nima qiladi"})}</a>')
        for p in r["parts"]:
            toc.append(f'<a class="sub" href="#{rid}-{p["id"]}">{bi(p["title"])}</a>')
            opts.append(f'<option value="{rid}-{p["id"]}">— {esc(plain(p["title"]["ru"]))}</option>')
        who = "".join(f'<span class="chip">{bi(w)}</span>' for w in r.get("who", []))
        parts = "\n".join(render_part(p, rid) for p in r["parts"])
        body.append(f"""<article class="role" id="{rid}">
<div class="role-h"><span class="ic">{icon(r.get("icon", "user"))}</span><div class="grow"><h2>{bi(r["title"])}</h2><p>{bi(r["lead"])}</p>
<div class="who">{who}</div></div>
<a class="btn sm" href="../slides/{did}.html#{dept_slide_index(dept, rid)}">{icon("play")}{bi({"ru": "Презентация", "uz": "Taqdimot"})}</a></div>
{parts}
</article>""")
    crumbs = f'<span>{bi(dept["title"])}</span>'
    right = f'<a class="btn sm" href="../slides/{did}.html?play=1">{icon("play")}<span class="lbl-long">{bi({"ru": "Смотреть видео", "uz": "Videoni ko&#39;rish"}, f=lambda x: x)}</span></a>'
    title = {"ru": f'{dept["title"]["ru"]} — инструкция ERP', "uz": f'{dept["title"]["uz"]} — ERP yo\'riqnomasi'}
    return head(title, 1) + topbar(1, crumbs, right) + f"""
<main class="wrap"><div class="layout">
<nav class="toc" aria-label="Оглавление">{''.join(toc)}</nav>
<div class="doc">
<div class="doc-h"><span class="eyebrow">{bi({"ru": "Пошаговая инструкция", "uz": "Bosqichma-bosqich yo'riqnoma"})}</span>
<h1>{bi(dept["title"])}</h1><p>{bi(dept["lead"])}</p>
<div class="btns"><a class="btn pri" href="../slides/{did}.html?play=1">{icon("play")}{bi({"ru": "Смотреть как видео", "uz": "Video kabi ko'rish"})}</a>
<a class="btn" href="../index.html#start">{icon("key")}{bi({"ru": "Как получить логин", "uz": "Loginni qanday olish"})}</a>
<a class="btn" href="{ERP}" target="_blank" rel="noopener">{icon("external")}{bi({"ru": "Открыть ERP", "uz": "ERP'ni ochish"})}</a></div></div>
<div class="mob-toc"><select aria-label="Раздел">{''.join(opts)}</select></div>
{''.join(body)}
</div></div></main>
{foot()}
</body></html>"""


# ------------------------------------------------------------------ презентация

def deck_slides(dept):
    """Слайды из той же разметки: обложка → на каждую роль заставка и по слайду на раздел → финал."""
    S = [{"kind": "cover", "role": None}]
    for r in dept["roles"]:
        S.append({"kind": "role", "role": r})
        for p in r["parts"]:
            if p.get("deck", True):
                S.append({"kind": "part", "role": r, "part": p})
    S.append({"kind": "end", "role": None})
    return S


def dept_slide_index(dept, rid):
    for i, s in enumerate(deck_slides(dept)):
        if s["kind"] == "role" and s["role"]["id"] == rid:
            return i + 1
    return 1


def cap_text(parts, lang):
    def one(x):
        t = (plain(x[lang]) if isinstance(x, dict) else plain(x)).strip()
        return t if not t or t[-1] in ".!?…»)" else t + "."
    t = " ".join(one(x) for x in parts if x)
    return re.sub(r"\s+", " ", t).strip()


def slides(dept):
    did = dept["id"]
    out = []
    for s in deck_slides(dept):
        k = s["kind"]
        if k == "cover":
            roles = "".join(f"<li>{bi(r['title'])}</li>" for r in dept["roles"])
            cap = {lg: cap_text([dept["title"], dept["lead"], dept.get("deck_intro")], lg) for lg in ("ru", "uz")}
            inner = f"""<div class="s-txt s-cover"><span class="s-kicker">Ilm Markazi ERP · {bi({"ru": "Видео-инструкция", "uz": "Video yo'riqnoma"})}</span>
<h2>{bi(dept["title"])}</h2><p>{bi(dept["lead"])}</p><ol class="s-steps">{roles}</ol>
<div class="btns"><a class="btn sm" href="../guide/{did}.html">{icon("book")}{bi({"ru": "Текстовая инструкция", "uz": "Matnli yo'riqnoma"})}</a></div></div>"""
            img = dept.get("cover_shot")
            out.append((inner, img, cap))
        elif k == "role":
            r = s["role"]
            parts = "".join(f"<li>{bi(p['title'])}</li>" for p in r["parts"])
            cap = {lg: cap_text([r["title"], r["lead"]], lg) for lg in ("ru", "uz")}
            inner = f"""<div class="s-txt"><span class="s-kicker">{bi(dept["title"])}</span><h2>{bi(r["title"])}</h2><p>{bi(r["lead"])}</p>
<ol class="s-steps">{parts}</ol></div>"""
            out.append((inner, r.get("shot"), cap))
        elif k == "part":
            r, p = s["role"], s["part"]
            steps = p.get("steps", [])[:6]
            lis = "".join(f"<li><span>{bi(st)}</span></li>" for st in steps)
            if not steps and p.get("pages"):
                lis = "".join(f"<li><span><b>{bi(lab)}</b> — {bi(what)}</span></li>" for _, lab, what in p["pages"][:6])
            if not steps and not p.get("pages") and p.get("check"):
                lis = "".join(f"<li><span>{bi(c)}</span></li>" for c in p["check"][:6])
            link = next((st.get("link") for st in steps if st.get("link")), None) or p.get("link") or (p["pages"][0][0] if p.get("pages") else None)
            intro = f"<p>{bi(p['intro'])}</p>" if p.get("intro") else ""
            capsrc = [p["title"], p.get("intro")] + [st for st in steps] if steps else [p["title"], p.get("intro")] + \
                [{"ru": f'{x[1]["ru"]} — {x[2]["ru"]}.', "uz": f'{x[1]["uz"]} — {x[2]["uz"]}.'} for x in p.get("pages", [])[:6]] + list(p.get("check", [])[:6])
            cap = {lg: cap_text(capsrc, lg) for lg in ("ru", "uz")}
            inner = f"""<div class="s-txt"><span class="s-kicker">{bi(r["title"])}</span><h2>{bi(p["title"])}</h2>{intro}
<ol class="s-steps">{lis}</ol><div class="btns">{open_btn(link)}</div></div>"""
            img = (p.get("shots") or [None])[0]
            out.append((inner, img, cap))
        else:
            cap = {"ru": "Готово. Откройте текстовую инструкцию, чтобы пройти шаги у себя, или сразу войдите в ERP.",
                   "uz": "Tayyor. Bosqichlarni o'zingizda bajarish uchun matnli yo'riqnomani oching yoki darhol ERP'ga kiring."}
            inner = f"""<div class="s-txt s-cover"><span class="s-kicker">{bi(dept["title"])}</span>
<h2>{bi({"ru": "Готово — теперь у себя", "uz": "Tayyor — endi o'zingizda"})}</h2>
<p>{bi({"ru": "Пройдите шаги в ERP. Если чего-то не видно в меню — у вашей роли нет доступа: напишите руководителю.", "uz": "Bosqichlarni ERP'da bajaring. Menyuda biror narsa ko'rinmasa — rolingizda ruxsat yo'q: rahbaringizga yozing."})}</p>
<div class="btns"><a class="btn pri" href="{ERP}" target="_blank" rel="noopener">{icon("external")}{bi({"ru": "Войти в ERP", "uz": "ERP'ga kirish"})}</a>
<a class="btn" href="../guide/{did}.html">{icon("book")}{bi({"ru": "Текстовая инструкция", "uz": "Matnli yo'riqnoma"})}</a>
<a class="btn" href="../index.html">{icon("grid")}{bi({"ru": "Все отделы", "uz": "Barcha bo'limlar"})}</a></div></div>"""
            out.append((inner, None, cap))
    html_s = []
    for i, (inner, img, cap) in enumerate(out):
        im = ""
        if img and img_tag(img["src"]):
            im = f'<div class="s-img{" phone" if img.get("phone") else ""}">{img_tag(img["src"], eager=i < 2)}</div>'
        cls = "slide" + ("" if im else " text-only")
        html_s.append(f'<section class="{cls}" data-cap-ru="{esc(cap["ru"])}" data-cap-uz="{esc(cap["uz"])}">{inner}{im}</section>')
    crumbs = f'<a href="../guide/{did}.html">{bi(dept["title"])}</a>'
    title = {"ru": f'{dept["title"]["ru"]} — видео-инструкция ERP', "uz": f'{dept["title"]["uz"]} — ERP video yo\'riqnomasi'}
    vbtn = f'<button class="icon-btn voice" aria-label="Озвучка / Ovoz">{icon("volume")}</button>'
    return head(title, 1, f'\n<link rel="stylesheet" href="../assets/slides.css?v={V}">', deck=True) + topbar(1, crumbs) + f"""
<main class="stage" aria-live="polite">{''.join(html_s)}</main>
<div class="bar"><div class="cap"></div>
<div class="ctl"><button class="icon-btn pv" aria-label="Назад">{icon("left")}</button><button class="icon-btn play"></button>
<button class="icon-btn nx" aria-label="Вперёд">{icon("right")}</button><div class="prog"></div><span class="cnt"></span>{vbtn}</div></div>
<script src="../assets/slides.js?v={V}"></script>
</body></html>"""


# ------------------------------------------------------------------ главная

def extra_btn(did):
    # У Академии есть отдельный сайт по должностям: поиск, видео, карточки (папка akademiya/)
    if did != "academy":
        return ""
    label = bi({"ru": "По должностям", "uz": "Lavozim bo'yicha"})
    return f"""\n<a class="btn sm" href="akademiya/">{icon("grid")}{label}</a>"""


def index(depts):
    from content.common import START
    cards = []
    for d in depts:
        chips = "".join(f'<span class="chip">{bi(r["title"])}</span>' for r in d["roles"])
        cards.append(f"""<article class="dept"><span class="ic">{icon(d.get("icon", "grid"))}</span><h3>{bi(d["title"])}</h3><p>{bi(d["lead"])}</p>
<div class="chips">{chips}</div>
<div class="btns"><a class="btn pri sm" href="guide/{d["id"]}.html">{icon("book")}{bi({"ru": "Инструкция", "uz": "Yo'riqnoma"})}</a>
<a class="btn sm" href="slides/{d["id"]}.html?play=1">{icon("play")}{bi({"ru": "Видео", "uz": "Video"})}</a>{extra_btn(d["id"])}</div></article>""")
    start = "".join(f"""<div class="c"><span class="num">{i + 1}</span><h3>{bi(s["title"])}</h3><p>{bi(s["text"])}</p>{open_btn(s.get("link"), label=s.get("link_label"))}</div>"""
                    for i, s in enumerate(START))
    return head(SITE["title"], 0) + topbar(0) + f"""
<main class="wrap">
<section class="hero"><span class="eyebrow">Ilm Markazi · ERP</span>
<h1>{bi(SITE["h1"])}</h1><p>{bi(SITE["lead"])}</p>
<div class="btns"><a class="btn pri" href="{ERP}" target="_blank" rel="noopener">{icon("external")}{bi({"ru": "Войти в ERP", "uz": "ERP'ga kirish"})}</a>
<a class="btn" href="guide/general.html">{icon("book")}{bi({"ru": "Общая инструкция для всех", "uz": "Hamma uchun umumiy yo'riqnoma"})}</a>
<a class="btn" href="slides/general.html?play=1">{icon("play")}{bi({"ru": "Видео: первый вход", "uz": "Video: birinchi kirish"})}</a></div></section>
<section id="start"><div class="sec-h"><div><h2>{bi({"ru": "С чего начать — 3 шага", "uz": "Nimadan boshlash — 3 qadam"})}</h2>
<p>{bi({"ru": "Одинаково для всех сотрудников", "uz": "Barcha xodimlar uchun bir xil"})}</p></div></div>
<div class="start">{start}</div></section>
<section id="depts"><div class="sec-h"><div><h2>{bi({"ru": "Отделы", "uz": "Bo'limlar"})}</h2>
<p>{bi({"ru": "Для руководителя и для каждой роли внутри отдела", "uz": "Rahbar va bo'limdagi har bir rol uchun"})}</p></div></div>
<div class="depts">{''.join(cards)}</div></section>
</main>
{foot()}
</body></html>"""


def main():
    depts = [importlib.import_module(f"content.{d}").DEPT for d in DEPT_ORDER]
    if os.path.isdir(OUT):
        for x in ("index.html", "guide", "slides", "assets") + (("img",) if IMG != os.path.join(OUT, "img") else ()):
            p = os.path.join(OUT, x)
            if os.path.isdir(p):
                shutil.rmtree(p)
            elif os.path.exists(p):
                os.remove(p)
    os.makedirs(os.path.join(OUT, "guide"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "slides"), exist_ok=True)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"))
    if IMG != os.path.join(OUT, "img"):
        os.makedirs(os.path.join(OUT, "img"), exist_ok=True)
        for f in os.listdir(IMG):
            if f.endswith(".webp"):
                shutil.copy2(os.path.join(IMG, f), os.path.join(OUT, "img", f))
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index([d for d in depts if d["id"] != "general"]))
    for d in depts:
        with open(os.path.join(OUT, "guide", f'{d["id"]}.html'), "w", encoding="utf-8") as f:
            f.write(guide(d))
        with open(os.path.join(OUT, "slides", f'{d["id"]}.html'), "w", encoding="utf-8") as f:
            f.write(slides(d))
    used = {sh["src"] for d in depts for r in d["roles"] for p in r["parts"] for sh in p.get("shots", [])} | \
        {x["src"] for d in depts for x in [d.get("cover_shot")] + [r.get("shot") for r in d["roles"]] if x}
    missing = sorted(u for u in used if not os.path.exists(os.path.join(IMG, f"{u}.ru.webp")))
    if IMG != os.path.join(OUT, "img"):   # в сайт кладём только скриншоты, на которые есть ссылки
        pages_html = "".join(open(os.path.join(dp, fn), encoding="utf-8").read()
                       for dp, _, fns in os.walk(OUT) for fn in fns if fn.endswith(".html"))
        refs = set(re.findall(r'img/([\w-]+\.(?:ru|uz)\.webp)', pages_html))
        for f in os.listdir(os.path.join(OUT, "img")):
            if f not in refs:
                os.remove(os.path.join(OUT, "img", f))
    print(f"собрано: {len(depts)} отделов → {OUT}" + (f"; нет картинок: {missing}" if missing else ""))


if __name__ == "__main__":
    main()
