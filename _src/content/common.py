"""Общее для всех отделов: адрес ERP, иконки, тексты главной, страницы меню (из Shell.tsx) и повторяющиеся разделы."""
import os

ERP = "https://ilm-markazi-agent.onrender.com"
DEPT_ORDER = ["general", "leadership", "sales", "academy", "finance", "hr", "marketing", "heads"]

ICONS = {
    "dot": '<circle cx="12" cy="12" r="3"/>',
    "external": '<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/>',
    "play": '<path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/><path d="M9 7h6"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9"/><path d="M17 6l3 3"/><path d="M15 8l2 2"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7"/><path d="M18 14a6.5 6.5 0 0 1 3.5 6"/>',
    "crown": '<path d="M3 8l4 4 5-7 5 7 4-4-2 11H5z"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "chart": '<path d="M4 20V10"/><path d="M10 20V4"/><path d="M16 20v-7"/><path d="M22 20H2"/>',
    "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
    "board": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8"/><path d="M12 16v4"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "coins": '<ellipse cx="9" cy="7" rx="6" ry="3"/><path d="M3 7v5c0 1.7 2.7 3 6 3"/><path d="M3 12v5c0 1.7 2.7 3 6 3"/><ellipse cx="16" cy="14" rx="5" ry="2.5"/><path d="M11 14v4c0 1.4 2.2 2.5 5 2.5s5-1.1 5-2.5v-4"/>',
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "megaphone": '<path d="M3 10v4h4l7 4V6L7 10z"/><path d="M17 9a3 3 0 0 1 0 6"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><path d="M12 7.5v.5"/>',
    "alert": '<path d="M12 3l10 18H2z"/><path d="M12 10v4"/><path d="M12 17.5v.5"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
    "left": '<path d="M15 5l-7 7 7 7"/>',
    "right": '<path d="M9 5l7 7-7 7"/>',
    "volume": '<path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M19 6a8 8 0 0 1 0 12"/>',
    "tg": '<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/><path d="M9 13l8-6"/>',
}

SITE = {
    "title": {"ru": "ERP Ilm Markazi — инструкции для отделов", "uz": "Ilm Markazi ERP — bo'limlar uchun yo'riqnomalar"},
    "h1": {"ru": "Как работать в ERP: пошагово для каждого отдела", "uz": "ERP'da qanday ishlash kerak: har bir bo'lim uchun bosqichma-bosqich"},
    "lead": {"ru": "Для руководителя — как подключить команду, проверить, что все на месте, и где смотреть отчёты. Для каждого сотрудника — как войти и что делать в течение дня. У каждого отдела есть видео-инструкция: нажмите «Видео» и смотрите, как ролик.",
             "uz": "Rahbar uchun — jamoani qanday ulash, hamma joyidaligini tekshirish va hisobotlarni qayerdan ko'rish. Har bir xodim uchun — qanday kirish va kun davomida nima qilish. Har bir bo'limda video yo'riqnoma bor: «Video» tugmasini bosing va rolik kabi ko'ring."},
    "desc": {"ru": "Пошаговые инструкции по ERP Ilm Markazi для руководителей отделов и сотрудников, на русском и узбекском.",
             "uz": "Ilm Markazi ERP bo'yicha bo'lim rahbarlari va xodimlar uchun bosqichma-bosqich yo'riqnomalar."},
    "foot": {"ru": "Ilm Markazi · инструкции по ERP · ноябрь 2026. Скриншоты сделаны на демо-копии ERP с вымышленными данными — у вас цифры и имена будут свои.",
             "uz": "Ilm Markazi · ERP yo'riqnomalari · 2026-yil noyabr. Skrinshotlar ERP'ning demo nusxasida, o'ylab topilgan ma'lumotlar bilan olingan — sizda raqam va ismlar boshqacha bo'ladi."},
}

START = [
    {"title": {"ru": "Получите логин у руководителя", "uz": "Loginni rahbaringizdan oling"},
     "text": {"ru": "Сами зарегистрироваться нельзя. Руководитель отдела собирает заявку на свою команду, администратор ERP создаёт логины, и руководитель лично передаёт каждому логин и пароль.",
              "uz": "O'zingiz ro'yxatdan o'ta olmaysiz. Bo'lim rahbari jamoasi uchun ariza yig'adi, ERP administratori loginlarni yaratadi va rahbar har biriga login va parolni shaxsan beradi."}},
    {"title": {"ru": "Войдите в ERP", "uz": "ERP'ga kiring"},
     "text": {"ru": "Откройте ERP по ссылке ниже — с компьютера или телефона. Введите логин и пароль. Ссылку можно сохранить на главный экран телефона.",
              "uz": "Quyidagi havola orqali ERP'ni oching — kompyuter yoki telefondan. Login va parolni kiriting. Havolani telefonning bosh ekraniga saqlab qo'yish mumkin."},
     "link": "/", "link_label": {"ru": "Открыть ERP", "uz": "ERP'ni ochish"}},
    {"title": {"ru": "Подключите Telegram", "uz": "Telegram'ni ulang"},
     "text": {"ru": "Нажмите на свой аватар → «Подключить». Бот сотрудников будет присылать задачи, напоминания и итоги дня, а входить можно будет без пароля.",
              "uz": "Avataringizni bosing → «Подключить» (tugma rus tilida). Xodimlar boti vazifalar, eslatmalar va kun yakunini yuboradi, kirish esa parolsiz bo'ladi."}},
]

# ------------------------------------------------------------------ страницы меню: подпись и описание прямо из ERP
NAV = {}
for line in open(os.path.join(os.path.dirname(__file__), "nav.tsv"), encoding="utf-8"):
    p = [x.strip().replace("\\'", "'") for x in line.split(" | ")]
    if len(p) == 5 and p[0] not in NAV and p[3]:
        NAV[p[0]] = ({"ru": p[1], "uz": p[2]}, {"ru": p[3], "uz": p[4]})


def P(view, what=None, label=None, link=True):
    """Строка таблицы страниц: (ссылка, название, зачем). what/label — свои тексты вместо описаний из меню ERP."""
    lab, sub = NAV.get(view, ({"ru": view, "uz": view}, {"ru": "", "uz": ""}))
    return (view if link else None, label or lab, what or sub)


def T(ru, uz, link=None, sub=None, link_label=None):
    """Шаг инструкции."""
    d = {"ru": ru, "uz": uz}
    if link:
        d["link"] = link
    if sub:
        d["sub"] = sub
    if link_label:
        d["link_label"] = link_label
    return d


def L(ru, uz):
    return {"ru": ru, "uz": uz}


def S(src, ru, uz, phone=False):
    return {"src": src, "cap": {"ru": ru, "uz": uz}, "phone": phone}


# ------------------------------------------------------------------ повторяющиеся разделы для руководителей
def connect_team(dept_ru, dept_uz, extra_ru="", extra_uz="", shots=None):
    """Как руководителю подключить свою команду к ERP: заявка → админ создаёт → раздать → проверить."""
    return {
        "id": "team", "title": L("Подключить команду: логины для сотрудников", "Jamoani ulash: xodimlar uchun loginlar"),
        "intro": L(f"Логины создаёт только администратор ERP. Ваша задача — собрать заявку на весь {dept_ru}, получить логины и лично раздать их сотрудникам.{extra_ru}",
                   f"Loginlarni faqat ERP administratori yaratadi. Sizning vazifangiz — butun {dept_uz} uchun ariza yig'ish, loginlarni olish va xodimlarga shaxsan tarqatish.{extra_uz}"),
        "steps": [
            T("Составьте список сотрудников отдела. Для каждого: **ФИО**, **должность**, **ID сотрудника** из реестра «Base Hodimlar» (например S012 или U081), нужная **роль в ERP**.",
              "Bo'lim xodimlari ro'yxatini tuzing. Har biri uchun: **F.I.Sh.**, **lavozim**, «Base Hodimlar» reyestridagi **xodim ID** (masalan S012 yoki U081), ERP'dagi kerakli **rol**.",
              sub=[L("Учителю и ассистенту добавьте имя точно так, как оно записано в группах — по нему откроются только их группы.",
                     "O'qituvchi va assistent uchun ismni guruhlarda qanday yozilgan bo'lsa, xuddi shunday qo'shing — shunga ko'ra faqat ularning guruhlari ochiladi."),
                   L("ID обязателен: по нему ERP связывает логин с карточкой сотрудника, посещаемостью и правами должности.",
                     "ID majburiy: shu orqali ERP loginni xodim kartasi, davomat va lavozim huquqlari bilan bog'laydi.")]),
            T("Отправьте список администратору ERP (в Telegram). Он создаёт логины в разделе [[Доступ и пароли]].",
              "Ro'yxatni ERP administratoriga (Telegram'da) yuboring. U loginlarni [[Kirish va parollar]] bo'limida yaratadi."),
            T("Администратор пришлёт каждому логин и пароль из 6 символов. Пароль показывается **один раз** — сохраните его и передайте сотруднику лично, не в общий чат.",
              "Administrator har biriga login va 6 belgili parol yuboradi. Parol **bir marta** ko'rsatiladi — uni saqlang va xodimga shaxsan bering, umumiy chatga emas."),
            T("Попросите каждого сразу войти в ERP, загрузить фото и подключить Telegram (аватар → [[Подключить]]).",
              "Har biridan darhol ERP'ga kirishni, rasm yuklashni va Telegram'ni ulashni so'rang (avatar → [[Подключить]]).", link="/"),
            T("Если сотрудник забыл пароль — напишите администратору: он нажмёт [[Новый пароль]], старый перестанет работать.",
              "Xodim parolni unutsa — administratorga yozing: u [[Yangi parol]] tugmasini bosadi, eskisi ishlamay qoladi."),
            T("Если сотрудник уволился — сообщите HR и администратору в тот же день: вход закрывают через [[Увольнение]] → [[Закрыть вход]].",
              "Xodim ishdan ketsa — o'sha kuniyoq HR va administratorga xabar bering: kirish [[Ishdan bo'shash]] → [[Kirishni yopish]] orqali yopiladi."),
        ],
        "note": {"kind": "ok", "text": L("Шаблон заявки: «ФИО — должность — ID — роль в ERP — (для учителя/ассистента) имя как в группах». Одна строка на человека.",
                                         "Ariza shabloni: «F.I.Sh. — lavozim — ID — ERP'dagi rol — (o'qituvchi/assistent uchun) guruhlardagi ism». Har bir odam uchun bitta qator.")},
        "shots": shots or [],
    }


ROLES_TABLE = [  # роль в ERP → кому выдавать
    (None, L("Админ", "Admin"), L("Полный доступ, создаёт логины. Только 1–2 человека.", "To'liq kirish, loginlarni yaratadi. Faqat 1–2 kishi.")),
    (None, L("CEO", "CEO"), L("Всё, кроме создания логинов: сводки, пульт, утверждение расходов.", "Loginlar yaratishdan tashqari hammasi: xulosalar, pult, xarajatlarni tasdiqlash.")),
    (None, L("РОП", "ROP"), L("Руководитель продаж: CRM всего отдела, пульт РОП, задачи менеджерам.", "Sotuv rahbari: butun bo'lim CRM'i, ROP pulti, menejerlarga vazifalar.")),
    (None, L("Менеджер", "Menejer"), L("Менеджер продаж: свои сделки, задачи, регистрация учеников.", "Sotuv menejeri: o'z bitimlari, vazifalar, o'quvchilarni ro'yxatga olish.")),
    (None, L("Руководитель Академии", "Akademiya rahbari"), L("Группы, команды, уроки, ученики, возвраты, зарплата Академии.", "Guruhlar, jamoalar, darslar, o'quvchilar, qaytarishlar, Akademiya ish haqi.")),
    (None, L("Учитель", "O'qituvchi"), L("Свои уроки, оценки, свободное время, зарплата.", "O'z darslari, baholar, bo'sh vaqt, ish haqi.")),
    (None, L("Ассистент", "Assistent"), L("Практика с учениками, свои группы, возвраты, зарплата.", "O'quvchilar bilan amaliyot, o'z guruhlari, qaytarishlar, ish haqi.")),
    (None, L("Финансист", "Moliyachi"), L("Операции, ведомость, бюджеты, долги учеников.", "Operatsiyalar, vedomost, byudjetlar, o'quvchilar qarzi.")),
    (None, L("HR", "HR"), L("Сотрудники, посещаемость, найм, увольнение, онбординг.", "Xodimlar, davomat, ishga olish, ishdan bo'shash, onbording.")),
    (None, L("Руководитель отдела", "Bo'lim rahbari"), L("Свои сотрудники и их посещаемость, согласование отсутствий.", "O'z xodimlari va ularning davomati, yo'qlik so'rovlarini kelishish.")),
    (None, L("Просмотр", "Ko'rish"), L("Отчёты и аналитика без права менять. Подходит маркетингу.", "O'zgartirish huquqisiz hisobot va tahlillar. Marketing uchun mos.")),
]
