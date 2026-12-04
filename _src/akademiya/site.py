"""Сайт-инструкция Академии из specs/*.py: роли, карточки, кадры, видео и поисковый индекс.
python3 site.py [папка_сайта]  →  <папка>/{index.html, img/*.jpg, video/*.mp4|jpg}
Исходные кадры — shots/*.png, видео — video/*.mp4. Если их нет рядом (правка только текста),
берутся уже собранные img/*.jpg и video/* из папки сайта.
Каждая карточка — на двух языках: основной текст в specs/<роль>.py, перевод — specs/tr_<роль>.py
(та же структура по id карточек). На странице переключатель UZ / RU."""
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

LANGS = ("uz", "ru")
# роль: ключ, спецификация, основной язык текстов, названия uz / ru, иконка, кратко uz / ru
ROLES = [
    ("teacher", "teacher", "uz", "O‘qituvchi", "Преподаватель", "book",
     "Dars, baholar, so‘rovlar, ish haqi", "Уроки, оценки, заявки, зарплата"),
    ("assistant", "assistant", "uz", "Assistent", "Ассистент", "phone",
     "Amaliyot, qo‘ng‘iroqlar, o‘quvchilar", "Практика, звонки, ученики"),
    ("roa", "roa", "ru", "Akademiya rahbari", "Руководитель Академии", "crown",
     "Umumiy holat, guruhlar, qaytarishlar, ish haqi", "Сводка, группы, возвраты, зарплата"),
    ("deputy", "deputy", "ru", "Rahbar o‘rinbosari", "Заместитель руководителя", "shield",
     "Startlar, takroriy to‘lovlar, qaytarishlar", "Старты, повторные платежи, возвраты"),
    ("manager", "manager", "ru", "Akademik menejer", "Академ-менеджер", "grid",
     "Guruhlar, Telegram, to‘lovlar", "Группы, Telegram, оплаты"),
    ("auditor", "auditor", "ru", "Nazoratchi", "Контролёр уроков", "check",
     "Darslar auditi, muddatlar, qoidabuzarliklar", "Аудит уроков, сроки, нарушения"),
]
# видео к карточкам: (роль, id карточки) → файл в video/, подпись uz / ru
VIDEOS = {
    ("teacher", "start"): ("t_lesson", "Darsni boshlash, baholash va yopish", "Начать урок, оценить и закрыть"),
    ("teacher", "req"): ("t_request", "Ko‘chirish so‘rovi", "Заявка на перенос урока"),
    ("assistant", "msg"): ("a_messenger", "Messenjer orqali amaliyot", "Практика через мессенджер"),
    ("assistant", "freeze"): ("a_card", "Muzlatish va qaytarish so‘rovi", "Заморозка и заявка на возврат"),
    ("roa", "requests"): ("roa_approve", "Ko‘chirish so‘rovini tasdiqlash", "Утвердить заявку на перенос"),
    ("roa", "newgroup"): ("roa_newgroup", "Yangi guruh yaratish", "Создать новую группу"),
    ("roa", "refunds"): ("roa_refund", "Qaytarish bo‘yicha qaror", "Решение по возврату"),
    ("deputy", "registry"): ("dep_registry", "Takroriy to‘lovlar reestri", "Реестр повторных платежей"),
    ("auditor", "form"): ("aud_audit", "Darsni chek-list bo‘yicha tekshirish", "Аудит урока по чек-листу"),
    ("manager", "payment"): ("man_payment", "To‘lov kiritish", "Внести оплату"),
    ("manager", "newgroup"): ("roa_newgroup", "Yangi guruh yaratish", "Создать новую группу"),
}
TXT_KEYS = ("eyebrow", "title", "sub", "lead", "steps", "marks", "items", "ask", "note", "warn")
PROBLEMS = []


def load(name):
    spec = importlib.util.spec_from_file_location(name, f"{G}/specs/{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def load_tr(name):
    return load(f"tr_{name}") if os.path.exists(f"{G}/specs/tr_{name}.py") else None


def esc(s):
    return html.escape(s or "")


def rich(s):
    out, b = [], False
    for part in html.escape(s or "", quote=False).split("**"):
        out.append(f"<b>{part}</b>" if b else part)
        b = not b
    return "".join(out)


def plain(s):
    return (s or "").replace("**", "")


def bi(uz, ru, raw=False):
    """Текст на двух языках: видна только половина выбранного языка."""
    f = (lambda x: x) if raw else esc
    return f'<span data-l="uz">{f(uz)}</span><span data-l="ru">{f(ru)}</span>'


def ru_topics(n):
    if n % 10 == 1 and n % 100 != 11:
        return f"{n} тема"
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return f"{n} темы"
    return f"{n} тем"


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
    im.save(out, quality=80, optimize=True, progressive=True)
    IMGS[key] = (f"img/{key}.jpg", im.width, im.height, mob)
    return IMGS[key]


def video(role, cid):
    v = VIDEOS.get((role, cid))
    if not v:
        return None
    name, t_uz, t_ru = v
    src = f"{G}/video/{name}.mp4"
    if os.path.exists(src):
        for ext in ("mp4", "jpg"):
            shutil.copy(f"{G}/video/{name}.{ext}", f"{OUT}/video/{name}.{ext}")
    elif not os.path.exists(f"{OUT}/video/{name}.mp4"):
        return None
    return {"src": f"video/{name}.mp4", "poster": f"video/{name}.jpg", "uz": t_uz, "ru": t_ru}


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


def both(role, lang, s, tr):
    """Карточка на двух языках: основной текст из spec, второй — из перевода (структура та же)."""
    other = "ru" if lang == "uz" else "uz"
    t = (tr.CARDS.get(s["id"]) if tr else None)
    if t is None:
        PROBLEMS.append(f"нет перевода {role}/{s['id']}")
        t = {}
    o = dict(s)
    o.update({k: v for k, v in t.items() if k in TXT_KEYS})
    for k in ("steps", "marks", "items"):
        if k in s and len(o.get(k) or []) != len(s[k]):
            PROBLEMS.append(f"{role}/{s['id']}: {k} — другая длина в переводе, взят основной текст")
            o[k] = s[k]
    for k in TXT_KEYS:
        if s.get(k) and not t.get(k) and tr:
            PROBLEMS.append(f"{role}/{s['id']}: нет поля {k} в переводе")
    return {lang: s, other: o}


def txt_inner(s):
    """Текстовая часть карточки на одном языке → (html, тексты для поиска)."""
    t = s["type"]
    parts, body = [], []
    if s.get("lead"):
        parts.append(f'<p class="lead">{rich(s["lead"])}</p>')
        body.append(plain(s["lead"]))
    if t == "shot":
        st = steps_of(s)
        if st:
            lis = "".join(f'<li><span class="n{"" if n else " dot"}">{n or ""}</span><span>{rich(x)}</span></li>' for n, x in st)
            parts.append(f'<ol class="steps">{lis}</ol>')
            body += [plain(x) for _, x in st]
    elif t == "marks":
        rows = "".join(f'<li><span class="mk m{k}">{esc(l)}</span><span>{rich(d)}</span></li>' for k, l, d in s["marks"])
        parts.append(f'<ul class="marks">{rows}</ul>')
        body += [f"{l} {plain(d)}" for _, l, d in s["marks"]]
    elif t == "flow":
        lis = "".join(f'<li><span class="fn">{i + 1}</span><div><h4>{esc(a)}</h4><p>{rich(b)}</p></div></li>' for i, (a, b) in enumerate(s["steps"]))
        parts.append(f'<ol class="flow">{lis}</ol>')
        body += [f"{a} {plain(b)}" for a, b in s["steps"]]
    elif t in ("rules", "daily"):
        lis = "".join(f'<li><span class="tk">{i + 1 if t == "daily" else "!"}</span><span>{rich(x)}</span></li>' for i, x in enumerate(s["items"]))
        parts.append(f'<ul class="rules {t}">{lis}</ul>')
        body += [plain(x) for x in s["items"]]
        if s.get("ask"):
            parts.append(f'<p class="ask">{rich(s["ask"])}</p>')
            body.append(plain(s["ask"]))
    for k in ("note", "warn"):
        if s.get(k):
            parts.append(f'<p class="{k}">{rich(s[k])}</p>')
            body.append(plain(s[k]))
    return "".join(parts), body


def card_html(role, lang, secs, s, tr):
    cid, t = s["id"], s["type"]
    V = both(role, lang, s, tr)
    anchor = f"{role}/{cid}"
    txts, idx = [], {"r": role, "c": cid}
    for L in LANGS:
        c = V[L]
        inner, body = txt_inner(c)
        link_t = "Havolani nusxalash" if L == "uz" else "Скопировать ссылку"
        txts.append(f'<div class="txt" data-l="{L}"><p class="eyebrow">{esc(c.get("eyebrow", ""))}</p>'
                    f'<h3>{esc(c["title"])}<button class="lnk" data-a="{anchor}" title="{link_t}" aria-label="{link_t}">#</button></h3>{inner}</div>')
        idx[L] = {"t": c["title"], "e": c.get("eyebrow", ""), "s": secs[L], "b": " · ".join(body)}
    media, kind = "", "text"
    vid = video(role, cid)
    vtag = lambda v: f'<video data-src="{v["src"]}" poster="{v["poster"]}" controls muted playsinline preload="none" loop></video>'
    if s.get("img") and t in ("shot", "marks"):
        src, w, h, mob = picture(s["img"])
        kind = "phone" if mob else "desk"
        alt = esc(f'{V["uz"]["title"]} · {V["ru"]["title"]}')
        img = f'<button class="zoom" data-full="{src}" aria-label="Kattalashtirish · Увеличить"><img src="{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></button>'
        if vid:
            media = (f'<div class="media {kind}"><div class="seg" role="tablist"><button class="on" data-v="img">{bi("Rasm", "Скриншот")}</button>'
                     f'<button data-v="vid">▶ {bi("Video", "Видео")}</button></div>'
                     f'<div class="pane img">{img}</div><div class="pane vid" hidden>{vtag(vid)}</div></div>')
        else:
            media = f'<div class="media {kind}">{img}</div>'
    elif vid:
        media = f'<div class="media desk">{vtag(vid)}</div>'
    h = f'<article class="card {kind}" id="c-{role}-{cid}">{"".join(txts)}{media}</article>'
    idx["v"] = bool(vid)
    return h, idx, vid


def sec_name(text):
    return text.split(":")[0].strip().rstrip(".")


def build_role(role, specname, lang, uz, ru, icon, bl_uz, bl_ru):
    S, T = load(specname), load_tr(specname)
    other = "ru" if lang == "uz" else "uz"
    if T is None:
        PROBLEMS.append(f"нет файла перевода specs/tr_{specname}.py")
    tr_secs = getattr(T, "SECTIONS", {}) if T else {}
    starts = {}
    for sid, txt in S.SECTIONS:
        if sid not in tr_secs:
            PROBLEMS.append(f"{role}: нет перевода раздела {sid}")
        starts[sid] = {lang: sec_name(txt), other: sec_name(tr_secs.get(sid, txt))}
    secs, sections, cards, index, vids = None, [], [], [], []
    cover = next((s for s in S.SLIDES if s["type"] == "cover"), None)
    for s in S.SLIDES:
        if s["id"] in starts:
            secs = starts[s["id"]]
            sections.append((s["id"], secs))
        if s["type"] in ("cover", "toc"):
            continue
        h, idx, v = card_html(role, lang, secs, s, T)
        cards.append((sections[-1][0], s["id"], h))
        index.append(idx)
        if v:
            vids.append((s["id"], v))
    first = {}
    for sid, cid, _ in cards:
        first.setdefault(sid, cid)
    chips = "".join(f'<a class="chip" href="#/{role}/{first[sid]}">{bi(n["uz"], n["ru"])}</a>' for sid, n in sections if sid in first)
    vstrip = ""
    if vids:
        items = "".join(f'<a class="vthumb" href="#/{role}/{cid}" data-play="1"><img src="{v["poster"]}" alt="" loading="lazy"><span class="play">▶</span>'
                        f'<span class="vt">{bi(v["uz"], v["ru"])}</span></a>' for cid, v in vids)
        vstrip = f'<section class="vids"><h2>{bi("Qisqa videolar", "Короткие видео")}</h2><div class="vrow">{items}</div></section>'
    body, cur = [], None
    names = dict(sections)
    for sid, cid, h in cards:
        if sid != cur:
            body.append(f'<h2 class="sech">{bi(names[sid]["uz"], names[sid]["ru"])}</h2>')
            cur = sid
        body.append(h)
    sub = {lang: cover.get("sub", "") if cover else "", other: ""}
    if cover and T and T.CARDS.get("cover", {}).get("sub"):
        sub[other] = T.CARDS["cover"]["sub"]
    page = (f'<section class="role" id="r-{role}" data-role="{role}" hidden>'
            f'<header class="rhead"><a class="back" href="#/">← {bi("Barcha lavozimlar", "Все должности")}</a>'
            f'<h1>{bi(uz, ru)}</h1><p class="rsub">{bi(sub["uz"], sub["ru"])}</p>'
            f'<nav class="chips">{chips}</nav></header>{vstrip}<div class="cards">{"".join(body)}</div></section>')
    n = len(cards)
    vc_uz = f" · {len(vids)} video" if vids else ""
    vc_ru = f" · {len(vids)} видео" if vids else ""
    tile = (f'<a class="tile" href="#/{role}"><span class="ic"><svg viewBox="0 0 24 24">{ICONS[icon]}</svg></span>'
            f'<span class="tt"><b>{bi(uz, ru)}</b><i>{bi(ru, uz)}</i></span>'
            f'<span class="bl">{bi(bl_uz, bl_ru)}</span><span class="ct">{bi(f"{n} mavzu{vc_uz}", f"{ru_topics(n)}{vc_ru}")}</span></a>')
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
       .replace("{{INDEX}}", json.dumps(index, ensure_ascii=False).replace("</", "<\\/"))
       .replace("{{ROLES}}", json.dumps(roles, ensure_ascii=False)))
open(f"{OUT}/index.html", "w").write(out)
size = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(OUT) for f in fs)
print("cards", len(index), "images", len(IMGS), "videos", sum(1 for x in index if x["v"]), "total MB", round(size / 1e6, 1))
leftover = sorted(set(re.findall(r'img/([\w]+)\.jpg', out)) ^ set(IMGS))
if leftover:
    print("img mismatch", leftover)
for p in PROBLEMS:
    print("!", p)
