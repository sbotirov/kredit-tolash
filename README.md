# Kredit to'lash — Telegram Mini App (MVP)

Bitta sahifali Mini App. Banklarning rasmiy kredit to'lash sahifalarini grid ko'rinishida ko'rsatadi
va tanlangan sahifani Telegram'ning ichki brauzerida ochadi.

- Asosiy grid doim to'liq alifbo ro'yxati, hech qachon qayta tartiblanmaydi.
- "So'nggi ishlatilgan" bloki birinchi kirishda yashirin. Biror bank ochilib, foydalanuvchi qaytgandan
  keyin tepada gorizontal lenta bo'lib chiqadi (6 tagacha, eng oxirgisi birinchi).
- Qaytganda ekran o'sha joyda qoladi: piksel emas, bank elementi bo'yicha tiklanadi, shuning uchun
  tepada blok paydo bo'lsa ham ko'rinish sakramaydi. Qaysi bankdan qaytgani qisqa ramka bilan belgilanadi.
  Foydalanuvchi eng tepada bo'lsa, tepada qoladi va yangi blokni ko'radi.
- Webview bank sahifasida turganda qayta yuklansa ham joy tiklanadi (30 daqiqa ichida, sessionStorage).
- Qidiruv: bank nomi yoki domeni bo'yicha. Qidiruv paytida "So'nggi" bloki yashiriladi.
- Telegram: tasdiqlash oynasi ochiq bo'lsa "Orqaga" tugmasi uni yopadi; grid scroll qilinganda
  ilova tasodifan yopilmasligi uchun vertikal swipe o'chirilgan.
- Bank ochilishidan oldin uning domeni ko'rsatiladi, foydalanuvchi qayerga ketayotganini ko'radi.
- **Hech qanday server, baza yoki shaxsiy ma'lumot yo'q.** "So'nggi ishlatilgan" ro'yxati
  foydalanuvchining qurilmasida saqlanadi: Telegram `DeviceStorage`, u bo'lmasa `localStorage`.

## Fayllar

```
dist/index.html      — butun ilova (HTML + CSS + JS, bitta fayl)
BANKS-CANDIDATES.md  — tekshirilishi kerak bo'lgan banklar ro'yxati
```

## Telegram Serverless'ga joylash

1. @BotFather'da botingiz uchun Serverless'ni yoqing, `CLI Access` bo'limidan tokenni oling.
2. Loyihani yarating va ulang:
   ```bash
   npm create @tgcloud/bot
   cd <loyiha-papkasi>
   npx tgcloud login
   ```
3. Shu arxivdagi `dist/` papkasini loyiha ildiziga ko'chiring.
4. `tgcloud.jsonc` faylida static hosting yoqilganini tekshiring:
   ```jsonc
   "static": { "source": "dist" }
   ```
5. Joylang:
   ```bash
   npx tgcloud push
   ```
   Push manzilni chiqaradi: `https://app<app_id>.tgcloud.ai/`.
6. @BotFather → botingiz → Mini App sozlamalari: shu manzilni Mini App URL qilib qo'ying
   (Main Mini App yoki menyu tugmasi).

> Eslatma: `index.html`ga `X-Frame-Options` qo'shmang. Telegram Web Mini App'larni iframe ichida ochadi.

## Yangi bank qo'shish

`dist/index.html` ichidagi `BANKS` massiviga bitta obyekt qo'shing:

```js
{
  id: "hamkorbank",                     // lotin harflarida, takrorlanmas
  name: "Hamkorbank",                   // ekranda ko'rinadigan nom
  url: "https://...rasmiy-sahifa.../",  // faqat bankning RASMIY domeni
  note: "Kredit raqamini kiriting."     // ixtiyoriy, tasdiqlash oynasida chiqadi
}
```

Tartib avtomatik: alifbo va so'nggi ishlatilganlar. Qo'lda saralash shart emas.

Qo'shishdan oldin tekshiring:
- sahifa bankning o'z domenida (`*.bankname.uz`);
- login talab qilinmaydi, kredit kodi/raqami bilan ochiladi;
- boshqa bank kartasi bilan to'lash mumkin.

## Bank sahifasi qanday ochiladi

Telegram ichida `Telegram.WebApp.openLink(url)` ishlatiladi. Mobil ilovada sahifa Telegram'ning ichki
brauzerida ochiladi (agar foydalanuvchi sozlamalarda tashqi brauzerni tanlamagan bo'lsa).
Bank sahifasini Mini App ichiga iframe qilib qo'yish ataylab qilinmagan: banklar odatda buni
xavfsizlik uchun bloklaydi, bundan tashqari bu foydalanuvchiga fishingdek ko'rinadi.

## Keyingi qadamlar (ixtiyoriy)

- To'lov kunidan oldin eslatma (bot + cron). Bu uchun kredit sanasini saqlash kerak bo'ladi,
  shuning uchun alohida rozilik so'rash kerak.
- Bank logotiplari: faqat bankning ruxsati bilan. Hozir nom bosh harflaridan avatar yasaladi.
