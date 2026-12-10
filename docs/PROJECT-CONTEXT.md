# Project context — Kredit to'lash Mini App

_Last updated: 2026-12-10. Written from the chat where the idea was researched and the MVP built._

## The idea
Many Uzbek banks let anyone repay a loan by entering a loan code on the bank's own website
(Kapitalbank: payloan.kapitalbank.uz — enter "Код кредита", see masked name, debt, monthly payment,
next date, pay with any Humo/Uzcard card). Each bank has its own page, nobody gathers them in one place.

**Product:** one Telegram Mini App listing those official pages. Tap → bank's page opens in Telegram.
**Positioning vs Payme / Click / Pulberry:** they ask you to add your card to *their* system; their
systems have had data leaks and disputed thefts. We hold **nothing**: no card, no account, no loan data.
The bank's own page does the payment. That is the trust argument and must stay true.

## Why the MVP is "links only" (decision record)
Researched 2026-12-10. Options considered:

| Option | Verdict |
|---|---|
| Call bank APIs and take payments ourselves | ❌ Bank pages use private internal APIs (no public API, no contract). Accepting/forwarding payments requires a Central Bank payment-organization licence: joint-stock company form, min. charter capital raised from 10 to 20 bn UZS, cybersecurity requirements (KPMG study for CBU, Sep 2026). Not realistic. |
| Be a payment agent of a licensed provider (ATMOS, Multicard, Paynet) | ⏳ Possible later. Law "On payments and payment systems" (ZRU-578): a payment agent is a non-bank legal entity with an agency contract with a bank or payment organization. Needs an LLC + contract; each creditor connected by the provider. This is what Pulberry does with ATMOS (Pulberry app + ATMOS acquiring, launched 2026). |
| Links to official pages, no data | ✅ **MVP.** No licence, no personal data, ships in days. |

Other facts gathered:
- **Open banking:** CBU pilot started in a regulatory sandbox (announced at FINNEXT Asia, 19 Nov 2026). No mandatory public bank APIs yet.
- **Personal data law** amended 26 Mar 2026: mandatory in-country storage now only for biometric/genetic data and telecom subscriber data; other data may go to approved countries (49-country list, Jul 2026). Irrelevant for the MVP (we store nothing), relevant if reminders/accounts are added.
- **Telegram Serverless** launched publicly by Durov at Blockchain Life, Dubai, 2 Dec 2026 (docs existed since Jul 2026, ~50k beta testers). Pricing/limits/region not documented.
- **Loan code = semi-secret.** Anyone with the code sees debt amount/date on the bank page. The app never asks for it. Early repayment usually only by the owner in the bank's app/office (Kapitalbank page says so) — third-party pages pay scheduled amounts.

## Bank list status
See `BANKS-CANDIDATES.md`. Summary: only **Kapitalbank** is fully confirmed; **Turonbank**
(cabinet.turonbank.uz, linked from the bank site as "Kredit to'lovlar") needs a login check.
SQB has a PINFL lookup on its site but payment happens in apps via QR. Many banks: app/Payme/Click only.
**Risk:** the product's value depends on how many banks have such pages. Saparboy is verifying from Uzbekistan
(bank sites often block foreign IPs, so remote checks fail).

## Possible next steps (not decided)
1. Grow the verified bank list (blocking for launch).
2. Bot with `/start` → Mini App button; channel post to launch (Saparboy runs a channel).
3. Optional "ID topish" bank type (e.g. SQB: site finds payment ID, payment in apps).
4. Later, with explicit consent: due-date reminders via bot + cron (would store a date + bank per user).
5. Much later: payment-agent model with a licensed provider.

## Owner preferences relevant here
- Strong privacy stance is the product's core message — don't dilute it.
- UX quality matters to him from day one (see `UX-SPEC.md`): no jumping lists, keep scroll position, minimal clutter.
- Footer must encourage responsible borrowing (avoid loans if possible; repay on time).
