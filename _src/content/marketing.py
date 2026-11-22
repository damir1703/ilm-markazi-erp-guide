from content.common import L, T, S, P

DEPT = {
    "id": "marketing", "icon": "megaphone",
    "title": L("Маркетинг", "Marketing"),
    "lead": L("Руководитель маркетинга смотрит, какие каналы и креативы приводят оплаты, а не просто лиды, и сколько стоит одна оплата.",
              "Marketing rahbari qaysi kanal va kreativlar shunchaki lid emas, to'lov olib kelishini va bitta to'lov qanchaga tushishini ko'radi."),
    "cover_shot": {"src": "m_mk_meta"},
    "roles": [
        {"id": "rom", "icon": "megaphone",
         "title": L("Руководитель маркетинга", "Marketing rahbari"),
         "lead": L("Отдельной роли маркетинга в ERP нет — выдаётся роль «Просмотр»: все отчёты без права менять, без зарплат и личных данных.",
                   "ERP'da marketing uchun alohida rol yo'q — «Ko'rish» roli beriladi: o'zgartirish huquqisiz, maosh va shaxsiy ma'lumotlarsiz barcha hisobotlar."),
         "who": [L("роль «Просмотр»", "«Ko'rish» roli")],
         "shot": {"src": "m_mk_meta"},
         "parts": [
             {"id": "access", "title": L("Доступ", "Kirish"),
              "steps": [
                  T("Попросите у CEO логин с ролью **«Просмотр»** (заявку передают администратору ERP).",
                    "CEO'dan **«Ko'rish»** rolli login so'rang (ariza ERP administratoriga beriladi)."),
                  T("Вам открыт раздел [[Маркетинг]] и остальные отчёты компании. Недоступны: пульт CEO, CRM, регистрация учеников, журнал оценок.",
                    "Sizga [[Marketing]] bo'limi va kompaniyaning boshqa hisobotlari ochiq. Ochiq emas: CEO pulti, CRM, o'quvchilarni ro'yxatga olish, baholash jurnali.", link="mk_sum"),
                  T("Дизайнерам и монтажёрам ERP не нужна. Если нужна — тоже «Просмотр».",
                    "Dizayner va montajchilarga ERP kerak emas. Kerak bo'lsa — u ham «Ko'rish»."),
              ]},
             {"id": "daily", "title": L("Каждое утро: 3 вопроса", "Har kuni ertalab: 3 savol"),
              "steps": [
                  T("[[Сводка маркетинга]]: сколько лидов и оплат вчера и за месяц, цена оплаты к плану.",
                    "[[Marketing xulosasi]]: kecha va oy davomida qancha lid va to'lov, reja bo'yicha to'lov narxi.", link="mk_sum"),
                  T("[[Креативы: цена оплаты]]: какие объявления приводят оплаты дёшево, а какие только лиды.",
                    "[[Kreativlar: to'lov narxi]]: qaysi e'lonlar arzon to'lov, qaysilari faqat lid olib keladi.", link="mk_creatives"),
                  T("[[Качество лидов]]: доля мусора и причины отказов. Мусор выше 65% — кандидат на паузу, даже если лид дешёвый.",
                    "[[Lid sifati]]: chiqindi ulushi va rad etish sabablari. Chiqindi 65% dan yuqori — lid arzon bo'lsa ham, pauza nomzodi.", link="mk_quality"),
              ],
              "note": {"kind": "ok", "text": L("Судите по цене оплаты и доле мусора, а не по цене лида: цена лида у адсетов почти одинакова, а цена оплаты различается в разы.",
                                               "To'lov narxi va chiqindi ulushiga qarab baho bering, lid narxiga emas: adsetlarda lid narxi deyarli bir xil, to'lov narxi esa bir necha barobar farq qiladi.")},
              "shots": [S("m_mk_creatives", "Креативы: цена оплаты", "Kreativlar: to'lov narxi")]},
             {"id": "pages", "title": L("Все страницы маркетинга", "Barcha marketing sahifalari"),
              "pages": [P("mk_sum"), P("mk_channels"), P("mk_meta"), P("mk_creatives"), P("mk_quality"), P("mk_cohorts"), P("tgads"), P("aksiya"), P("bepul")],
              },
             {"id": "money", "title": L("Бюджет и расходы", "Byudjet va xarajatlar"),
              "check": [
                  L("Лимит маркетинга на месяц задают финансист и CEO в «Бюджетах и заявках».", "Marketingning oylik limitini moliyachi va CEO «Byudjet va arizalar»da belgilaydi."),
                  L("Заявку на расход (подрядчик, съёмка, сервис) отправьте финансисту: отдел, статья, сумма, зачем. Он заведёт её в ERP, CEO утвердит.", "Xarajat arizasini (pudratchi, suratga olish, servis) moliyachiga yuboring: bo'lim, modda, summa, nima uchun. U ERP'ga kiritadi, CEO tasdiqlaydi."),
                  L("Расход на рекламу Meta ERP подтягивает из кабинета сама.", "Meta reklamasi xarajatini ERP kabinetdan o'zi oladi."),
              ]},
         ]},
    ],
}
