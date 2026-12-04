"""Сайт-инструкция Академии из specs/*.py: роли, карточки, кадры, видео и поисковый индекс.
python3 site.py [папка_сайта]  →  <папка>/{index.html, img/*.jpg, video/*.mp4|jpg}
Исходные кадры — shots/*.png, видео — video/*.mp4. Если их нет рядом (правка только текста),
берутся уже собранные img/*.jpg и video/* из папки сайта."""
import html
import importlib.util
import json
import os
import re
import shutil
import sys

from PIL import Image

G = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else f"{G}/site/akademiya"
os.makedirs(f"{OUT}/img", exist_ok=True)
os.makedirs(f"{OUT}/video", exist_ok=True)

# роль: ключ, спецификация, язык, названия uz / ru, иконка, кому
ROLES = [
    ("teacher", "teacher", "uz", "O‘qituvchi", "Преподаватель", "book", "Dars, baholar, so‘rovlar, ish haqi"),
    ("assistant", "assistant", "uz", "Assistent", "Ассистент", "phone", "Amaliyot, qo‘ng‘iroqlar, o‘quvchilar"),
    ("roa", "roa", "ru", "Akademiya rahbari", "Руководитель Академии", "crown", "Сводка, группы, возвраты, зарплата"),
    ("deputy", "deputy", "ru", "Rahbar o‘rinbosari", "Заместитель руководителя", "shield", "Старты, повторные платежи, возвраты"),
    ("manager", "manager", "ru", "Akademik menejer", "Академ-менеджер", "grid", "Группы, Telegram, оплаты"),
    ("auditor", "auditor", "ru", "Nazoratchi", "Контролёр уроков", "check", "Аудит уроков, сроки, нарушения"),
]
# видео к карточкам: (роль, id карточки) → файл в video/
VIDEOS = {
    ("teacher", "start"): ("t_lesson", "Darsni boshlash, baholash va yopish"),
    ("teacher", "req"): ("t_request", "Ko‘chirish so‘rovi"),
    ("assistant", "msg"): ("a_messenger", "Messenjer orqali amaliyot"),
    ("assistant", "freeze"): ("a_card", "Muzlatish va qaytarish so‘rovi"),
    ("roa", "requests"): ("roa_approve", "Утвердить заявку на перенос"),
    ("roa", "newgroup"): ("roa_newgroup", "Создать новую группу"),
    ("roa", "refunds"): ("roa_refund", "Решение по возврату"),
    ("deputy", "registry"): ("dep_registry", "Реестр повторных платежей"),
    ("auditor", "form"): ("aud_audit", "Аудит урока по чек-листу"),
    ("manager", "payment"): ("man_payment", "Внести оплату"),
    ("manager", "newgroup"): ("roa_newgroup", "Создать новую группу"),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, f"{G}/specs/{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def rich(s):
    out, b = [], False
    for part in html.escape(s or "", quote=False).split("**"):
        out.append(f"<b>{part}</b>" if b else part)
        b = not b
    return "".join(out)


def plain(s):
    return (s or "").replace("**", "")


ICONS = {
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5v14z"/><path d="M6.5 17A2.5 2.5 0 0 0 4 19.5 2.5 2.5 0 0 0 6.5 22H20v-5"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
    "crown": '<path d="M3 7l4 4 5-7 5 7 4-4-2 11H5z"/><path d="M5 21h14"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    "check": '<path d="M9 11l3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
}
IMGS = {}


def picture(key):
    """JPG для сайта: телефон 720px, компьютер 1600px."""
    if key in IMGS:
        return IMGS[key]
    src = f"{G}/shots/{key}.png"
    out = f"{OUT}/img/{key}.jpg"
    if not os.path.exists(src):
        im = Image.open(out)
        IMGS[key] = (f"img/{key}.jpg", im.width, im.height, im.width / im.height < 0.8)
        return IMGS[key]
    im = Image.open(src).convert("RGB")
    mob = im.width / im.height < 0.8
    tw = 720 if mob else 1600
    if im.width > tw:
        im = im.resize((tw, int(im.height * tw / im.width)), Image.LANCZOS)
    out = f"{OUT}/img/{key}.jpg"
    im.save(out, quality=80, optimize=True, progressive=True)
    IMGS[key] = (f"img/{key}.jpg", im.width, im.height, mob)
    return IMGS[key]


def video(role, cid):
    v = VIDEOS.get((role, cid))
    if not v:
        return None
    name, title = v
    src = f"{G}/video/{name}.mp4"
    if os.path.exists(src):
        for ext in ("mp4", "jpg"):
            shutil.copy(f"{G}/video/{name}.{ext}", f"{OUT}/video/{name}.{ext}")
    elif not os.path.exists(f"{OUT}/video/{name}.mp4"):
        return None
    return {"src": f"video/{name}.mp4", "poster": f"video/{name}.jpg", "title": title}


def steps_of(s):
    """Шаги: строка — номер по порядку; (n, текст) — явный номер, 0 — точка."""
    items, k = [], 0
    for x in s.get("steps") or []:
        if isinstance(x, tuple):
            n, t = x
            n = n or None
        else:
            k += 1
            n, t = (k if s.get("numbered", True) else None), x
        items.append((n, t))
    return items


def card_html(role, lang, sec, s, cid):
    t = s["type"]
    parts, body_txt = [], []
    if s.get("lead"):
        parts.append(f'<p class="lead">{rich(s["lead"])}</p>')
        body_txt.append(plain(s["lead"]))
    if t == "shot":
        st = steps_of(s)
        if st:
            lis = "".join(f'<li><span class="n{"" if n else " dot"}">{n or ""}</span><span>{rich(x)}</span></li>' for n, x in st)
            parts.append(f'<ol class="steps">{lis}</ol>')
            body_txt += [plain(x) for _, x in st]
    elif t == "marks":
        rows = "".join(f'<li><span class="mk m{k}">{html.escape(l)}</span><span>{rich(d)}</span></li>' for k, l, d in s["marks"])
        parts.append(f'<ul class="marks">{rows}</ul>')
        body_txt += [f"{l} {plain(d)}" for _, l, d in s["marks"]]
    elif t == "flow":
        lis = "".join(f'<li><span class="fn">{i + 1}</span><div><h4>{html.escape(a)}</h4><p>{rich(b)}</p></div></li>' for i, (a, b) in enumerate(s["steps"]))
        parts.append(f'<ol class="flow">{lis}</ol>')
        body_txt += [f"{a} {plain(b)}" for a, b in s["steps"]]
    elif t in ("rules", "daily"):
        lis = "".join(f'<li><span class="tk">{i + 1 if t == "daily" else "!"}</span><span>{rich(x)}</span></li>' for i, x in enumerate(s["items"]))
        parts.append(f'<ul class="rules {t}">{lis}</ul>')
        body_txt += [plain(x) for x in s["items"]]
        if s.get("ask"):
            parts.append(f'<p class="ask">{rich(s["ask"])}</p>')
            body_txt.append(plain(s["ask"]))
    for k, cls in (("note", "note"), ("warn", "warn")):
        if s.get(k):
            parts.append(f'<p class="{cls}">{rich(s[k])}</p>')
            body_txt.append(plain(s[k]))
    ru = s.get("aside") if lang == "uz" else None
    if ru:
        parts.append(f'<details class="ru"><summary>Ruscha · По-русски</summary><p>{html.escape(ru)}</p></details>')
    media, kind = "", "text"
    vid = video(role, cid)
    if s.get("img") and t in ("shot", "marks"):
        src, w, h, mob = picture(s["img"])
        kind = "phone" if mob else "desk"
        alt = html.escape(s["title"])
        img = f'<button class="zoom" data-full="{src}" aria-label="Kattalashtirish · Увеличить"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></button>'
        if vid:
            lab = ("Rasm", "Video") if lang == "uz" else ("Скриншот", "Видео")
            media = (f'<div class="media {kind}"><div class="seg" role="tablist"><button class="on" data-v="img">{lab[0]}</button><button data-v="vid">▶ {lab[1]}</button></div>'
                     f'<div class="pane img">{img}</div><div class="pane vid" hidden><video data-src="{vid["src"]}" poster="{vid["poster"]}" controls muted playsinline preload="none" loop></video></div></div>')
        else:
            media = f'<div class="media {kind}">{img}</div>'
    elif vid:
        media = f'<div class="media desk"><video data-src="{vid["src"]}" poster="{vid["poster"]}" controls muted playsinline preload="none" loop></video></div>'
    anchor = f"{role}/{cid}"
    link_t = "Havola" if lang == "uz" else "Ссылка"
    h = (f'<article class="card {kind}" id="c-{role}-{cid}" data-sec="{html.escape(sec)}">'
         f'<div class="txt"><p class="eyebrow">{html.escape(s.get("eyebrow", ""))}</p>'
         f'<h3>{html.escape(s["title"])}<button class="lnk" data-a="{anchor}" title="{link_t}" aria-label="{link_t}">#</button></h3>'
         f'{"".join(parts)}</div>{media}</article>')
    idx = {"r": role, "c": cid, "t": s["title"], "s": sec, "e": s.get("eyebrow", ""), "b": " · ".join(body_txt), "ru": ru or "", "v": bool(vid)}
    return h, idx, vid


def build_role(role, specname, lang, uz, ru, icon, blurb):
    S = load(specname)
    starts = {st: d for st, d in S.SECTIONS}
    sec, sections, cards, index, vids = "", [], [], [], []
    cover = next((s for s in S.SLIDES if s["type"] == "cover"), None)
    for s in S.SLIDES:
        if s["id"] in starts:
            sec = starts[s["id"]].split(":")[0].strip().rstrip(".")
            sections.append((s["id"], sec))
        if s["type"] in ("cover", "toc"):
            continue
        h, idx, v = card_html(role, lang, sec, s, s["id"])
        if sections and sections[-1][0] == s["id"]:
            pass
        cards.append((sec, s["id"], h))
        index.append(idx)
        if v:
            vids.append((s["id"], v))
    # первый id каждого раздела, у которого есть карточка
    first = {}
    for sec_name, cid, _ in cards:
        first.setdefault(sec_name, cid)
    chips = "".join(f'<a class="chip" href="#/{role}/{first[n]}">{html.escape(n)}</a>' for _, n in sections if n in first)
    vstrip = ""
    if vids:
        vt = "Qisqa videolar" if lang == "uz" else "Короткие видео"
        items = "".join(f'<a class="vthumb" href="#/{role}/{cid}" data-play="1"><img src="{v["poster"]}" alt="" loading="lazy"><span class="play">▶</span><span class="vt">{html.escape(v["title"])}</span></a>' for cid, v in vids)
        vstrip = f'<section class="vids"><h2>{vt}</h2><div class="vrow">{items}</div></section>'
    body, cur = [], None
    for sec_name, cid, h in cards:
        if sec_name != cur:
            body.append(f'<h2 class="sech">{html.escape(sec_name)}</h2>')
            cur = sec_name
        body.append(h)
    sub = html.escape(cover.get("sub", "")) if cover else ""
    title = f"{uz} · {ru}"
    page = (f'<section class="role" id="r-{role}" data-role="{role}" hidden>'
            f'<header class="rhead"><a class="back" href="#/">← Barcha bo‘limlar · Все разделы</a>'
            f'<h1>{html.escape(uz if lang == "uz" else ru)}</h1><p class="rsub">{html.escape(ru if lang == "uz" else uz)} — {sub}</p>'
            f'<nav class="chips">{chips}</nav></header>{vstrip}<div class="cards">{"".join(body)}</div></section>')
    tile = (f'<a class="tile" href="#/{role}"><span class="ic"><svg viewBox="0 0 24 24">{ICONS[icon]}</svg></span><span class="tt"><b>{html.escape(uz)}</b><i>{html.escape(ru)}</i></span>'
            f'<span class="bl">{html.escape(blurb)}</span><span class="ct">{len(cards)} {"mavzu" if lang == "uz" else "тем"}{f" · {len(vids)} video" if vids else ""}</span></a>')
    return page, tile, index, {"k": role, "uz": uz, "ru": ru}


pages, tiles, index, roles = [], [], [], []
for r in ROLES:
    p, t, i, meta = build_role(*r)
    pages.append(p)
    tiles.append(t)
    index += i
    roles.append(meta)
tpl = open(f"{G}/site_tpl.html").read()
out = (tpl.replace("{{TILES}}", "".join(tiles)).replace("{{PAGES}}", "".join(pages))
       .replace("{{INDEX}}", json.dumps(index, ensure_ascii=False)).replace("{{ROLES}}", json.dumps(roles, ensure_ascii=False)))
open(f"{OUT}/index.html", "w").write(out)
size = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(OUT) for f in fs)
print("cards", len(index), "images", len(IMGS), "videos", sum(1 for x in index if x["v"]), "total MB", round(size / 1e6, 1))
leftover = sorted(set(re.findall(r'img/([\w]+)\.jpg', out)) ^ set(IMGS))
if leftover:
    print("img mismatch", leftover)
