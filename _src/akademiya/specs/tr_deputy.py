# Перевод specs/deputy.py на узбекский. Ключи CARDS — id карточек исходника.
LANG = "uz"
TITLE = "Akademiya rahbari o‘rinbosari uchun ERP yo‘riqnomasi"
SECTIONS = {
    "home": "«Основной»: guruh startlari, takroriy to‘lovlar va kunlik vazifalar.",
    "refunds": "Qaytarishlar: qo‘ng‘iroq qilish va o‘quvchini saqlab qolish.",
    "pay": "Ish haqim va har kungi tartib.",
}
CARDS = {
    "cover": dict(
        eyebrow="Ilm Markazi · Akademiya",
        title="Akademiya rahbari o‘rinbosari uchun ERP yo‘riqnomasi",
        sub="Guruh startlari, takroriy to‘lovlar, o‘quvchilarni saqlab qolish va qaytarishlar",
    ),
    "home": dict(
        eyebrow="Bosh sahifa · Основной",
        title="O‘rinbosarning bosh sahifasi",
        lead="Guruhlar starti, takroriy to‘lovlar va qaytarishlar — bugungi vazifalar.",
        steps=["**Период** (davr): bugun, ertaga, hafta, oy yoki sanalar. Pastda — jamoa, o‘qituvchi va guruh bo‘yicha filtrlar.",
               "**Требуют внимания** (e‘tibor talab qiladi) — vazifa yopilmaguncha ro‘yxatda qoladi.",
               "**Чек-лист** — guruhning startga tayyorlik chek-listini ochish."],
        note="Plitkalar: faol guruhlar, yig‘ilmoqda, startga tayyor, davrdagi start (o‘z vaqtida / kechikib / boshlanmagan), birinchi dars haqidagi eslatmani kutayotganlar, takroriy to‘lovlar fakt/reja, muddati o‘tgan, o‘rinbosarni kutayotgan qaytarishlar.",
    ),
    "registry": dict(
        eyebrow="Takroriy to‘lovlar",
        title="Takroriy to‘lovlar reestri",
        lead="To‘lov jadvali bor har bir o‘quvchi: to‘lov qismlari, muddatlar, qancha tushgani va qancha qolgani.",
        steps=["**Реестр повторных платежей** — bosh sahifaning pastida.",
               "**Фильтры**: va‘da qilingan, lekin muddati o‘tgan to‘lovlar, bugun to‘lov, yaqin 5 kunda, balans minusda, 300 000 gacha, qisman va to‘liq to‘langan.",
               "**Позвонить** (qo‘ng‘iroq qilish) — ERPdan qo‘ng‘iroq.",
               "**Напомнил** (eslatdim) — eslatmani belgilash.",
               "**Результат и обещание** (natija va va‘da) — o‘quvchi nima deganini va qachon to‘lashga va‘da berganini yozib qo‘yish."],
        note="«Ассистенту» — vazifani assistentga topshirish. «История контактов» — o‘quvchi bo‘yicha barcha qo‘ng‘iroqlar va belgilar.",
    ),
    "refunds": dict(
        eyebrow="Qaytarishlar · Возвраты",
        title="Qaytarish: o‘quvchini saqlab qolishga urinish",
        lead="Assistentdan kelgan so‘rov avval sizga keladi. O‘quvchiga qo‘ng‘iroq qiling va uni saqlab qolishga harakat qiling.",
        steps=["**Ждут заместителя** (o‘rinbosarni kutmoqda) — sizning so‘rovlaringiz.",
               "**Результат контакта** (aloqa natijasi) — suhbat natijasini yozish.",
               "**Ученик сохранён** (o‘quvchi saqlab qolindi) — o‘quvchi o‘qishni davom ettiradi, so‘rov yopiladi.",
               "**Передать руководителю** (rahbarga uzatish) — saqlab qolishning iloji bo‘lmadi, rahbar hal qiladi.",
               "**Как идёт возврат** — so‘rov → o‘rinbosar → rahbar → 1-sanada to‘lab berish."],
        note="So‘rovda sabab va hisob-kitob ko‘rinadi: to‘langan summa minus o‘tilgan darslar minus komplekt 500 000.",
    ),
    "pay": dict(
        eyebrow="Ish haqi · Моя зарплата",
        title="Ish haqim",
        lead="Fiks va oy davomidagi takroriy tushumlardan KPI.",
        steps=[(0, "**Итого** (jami), fiks, KPI va takroriy to‘lovlar rejasining bajarilishi."),
               (0, "**Расчёт** (hisob-kitob) — takroriy to‘lovlar rejasi, haqiqatda tushgan summa, bajarilish foizi, KPI."),
               (0, "**Платежи** (to‘lovlar) — KPI qaysi to‘lovlardan yig‘ilgani.")],
        note="KPI faqat haqiqatda tushgan takroriy to‘lovlardan hisoblanadi; yangi sotuvning birinchi to‘lovi kirmaydi. Tushumlar bekor qilinsa, baza kamayadi. Fiks va foiz «Правила Академии» bo‘limida belgilanadi.",
    ),
    "daily": dict(
        eyebrow="Har kuni",
        title="O‘rinbosarning kun tartibi",
        items=["**Основной** → «Требуют внимания»: vazifalarni yoping.",
               "Starti bugun va ertaga bo‘ladigan guruhlar — **чек-лист готовности**.",
               "**Реестр платежей**: muddati o‘tgan va‘dalar va bugungi to‘lovlar — qo‘ng‘iroq qiling.",
               "Har bir qo‘ng‘iroqdan keyin **результат и обещание** ni yozing.",
               "**Возвраты** → «Ждут заместителя»: qo‘ng‘iroq qiling, saqlab qoling yoki rahbarga uzating."],
    ),
}
