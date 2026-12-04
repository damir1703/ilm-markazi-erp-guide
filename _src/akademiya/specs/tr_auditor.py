# Перевод specs/auditor.py на узбекский. Ключи CARDS — id карточек исходника.
LANG = "uz"
TITLE = "Nazoratchi uchun ERP yo‘riqnomasi"
SECTIONS = {
    "home": "«Основной»: qanchasini tekshirish kerak va nimaning muddati o‘tgan.",
    "audit": "Dars auditi: chek-list va saqlash.",
    "watch": "Darslar nazorati va ish haqim.",
}
CARDS = {
    "cover": dict(
        eyebrow="Ilm Markazi · Akademiya",
        title="Nazoratchi uchun ERP yo‘riqnomasi",
        sub="Dars yozuvlarini chek-list bo‘yicha tekshirish, muddatlar va vaqt bo‘yicha qoidabuzarliklar",
    ),
    "home": dict(
        eyebrow="Bosh sahifa · Основной",
        title="Nazoratchining bosh sahifasi",
        lead="Tekshirildi, tekshirish kerak, qoldi, muddati o‘tgan, o‘rtacha sifat va jarimalar.",
        steps=["**Период** (davr) — bugun, hafta, oy yoki o‘zingiz tanlagan sanalar.",
               "**Частые ошибки** (tez-tez uchraydigan xatolar) — chek-listning qaysi bandlari ko‘proq uchraydi.",
               "**Просроченные проверки** (muddati o‘tgan tekshiruvlar) — eng eskilari yuqorida, ulardan boshlang."],
        warn="Tekshiruv muddati — dars tugaganidan keyin **24 soat**. Muddati o‘tgan darsni baribir tekshirish kerak; har biri uchun — rahbar tasdiqlaganidan keyin jarima.",
    ),
    "audit": dict(
        eyebrow="Audit",
        title="Tekshiriladigan darslar",
        steps=["**Мои** — sizga biriktirilgan darslar; **Все** — Akademiyaning barcha darslari.",
               "**Уроки на проверку** — 14 kun ichida o‘tilgan va hali tekshirilmagan darslar. Darsni bosing."],
        note="O‘ngda maslahat: boshlang‘ich 100%, qoidabuzarliklar uchun ayirmalar, kechikish yoki erta tugatish — har daqiqa uchun minus 2%. 50% va undan past — qizil rangda.",
    ),
    "form": dict(
        eyebrow="Audit",
        title="Dars chek-listi",
        steps=["**Урок** — tanlangan dars ajratib ko‘rsatiladi.",
               "**Нарушения** (qoidabuzarliklar) — ko‘rgan hamma narsani belgilang: dars ogohlantirmasdan o‘tkazilmagan, shovqinli ovoz, fon va yorug‘lik, kamera o‘chiq, zerikarli dars, beqaror internet.",
               "**Опоздание / раннее завершение** (kechikish / erta tugatish) — daqiqalarni − va + tugmalari bilan kiriting.",
               "**Комментарий** (izoh) — aynan nima noto‘g‘ri bo‘lgani.",
               "**Сохранить аудит** (auditni saqlash)."],
        note="O‘ngda — sifat natijasi va 50% chegarasi. Tizim «Начать»/«Закрыть» tugmalari bo‘yicha topgan kechikish «Контроль уроков» bo‘limida tasdiqlanadi va bu yerda ikkinchi marta ayirilmaydi.",
        warn="Sifat 50% va undan past: birinchi holat — ogohlantirish, ikkinchisi — jarima, uchinchisi — ishni to‘xtatish haqida qaror.",
    ),
    "watch": dict(
        eyebrow="Nazorat",
        title="«Контроль уроков»: vaqt bo‘yicha qoidabuzarliklar",
        lead="Tizim jadvalni va «Начать» hamda «Закрыть» bosilgan vaqtni o‘zi solishtiradi. Har bir qoidabuzarlik qaror kutadi.",
        steps=["**Отклонить** (rad etish) — qoidabuzarlik bo‘lmagan (masalan, dars ko‘chirilgan).",
               "**Подтвердить** (tasdiqlash) — qoidabuzarlik reglament bo‘yicha tasdiqlandi."],
    ),
    "pay": dict(
        eyebrow="Ish haqi · Моя зарплата",
        title="Ish haqim",
        steps=[(0, "**Итоговая зарплата** (yakuniy ish haqi) — fiks plus KPI minus jarimalar; avans va yana qancha olish qolgani."),
               (0, "**Из чего сложился KPI** — siz tekshirgan darslar bo‘yicha o‘qituvchilarga berilgan jarimalar."),
               (0, "**Мои штрафы** (mening jarimalarim) — dars muddatida tekshirilmagan; rahbar tasdiqlaganidan keyin ushlab qolinadi.")],
        note="KPI — siz tekshirgan jonli darslar bo‘yicha o‘qituvchilarga tasdiqlangan jarimalardan ulush. Ofis qoidalari va ishga kechikish uchun jarimalar kirmaydi.",
    ),
    "daily": dict(
        eyebrow="Har kuni",
        title="Nazoratchining kun tartibi",
        items=["**Основной** → «Просроченные проверки» — eng eskilaridan boshlang.",
               "**Аудит уроков** → «Мои»: har bir darsni 24 soat ichida tekshiring.",
               "Har bir auditda — **комментарий**: aynan nima noto‘g‘ri.",
               "**Контроль уроков**: vaqt bo‘yicha qoidabuzarliklarni tasdiqlang yoki rad eting."],
    ),
}
