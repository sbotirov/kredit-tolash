// handlers/message.js — runs on each `message` update (Telegram Serverless).
// Answers /start with a short intro. Reads nothing, stores nothing.
// The Mini App itself is opened from the bot's menu button (set in @BotFather).

import { api } from 'sdk';

export default async function (message) {
  if (message.chat?.type !== 'private') return;
  const text = (message.text ?? '').trim();
  if (!text.startsWith('/start')) return;

  await api.sendMessage({
    chat_id: message.chat.id,
    text:
      "Assalomu alaykum! Bu ilova banklarning rasmiy kredit to'lash sahifalarini bir joyda ko'rsatadi.\n\n" +
      "Pastdagi «Ochish» tugmasini bosing, bankni tanlang — uning o'z sahifasi Telegram ichida ochiladi.\n\n" +
      "Biz karta raqami, kredit kodi yoki shaxsiy ma'lumot so'ramaymiz va saqlamaymiz.",
  });
}
