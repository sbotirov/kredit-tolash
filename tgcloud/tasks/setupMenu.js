// tasks/setupMenu.js — one-off setup: makes the bot's menu button (bottom left,
// next to the message field) open the Mini App for every chat.
// Run once after the app URL changes:  npx tgcloud run tasks/setupMenu
// Never enqueued or scheduled.

import { api } from 'sdk';
import { APP_URL, OPEN_TEXT } from '../lib/app.js';

export default async function () {
  await api.setChatMenuButton({
    menu_button: { type: 'web_app', text: OPEN_TEXT, web_app: { url: APP_URL } },
  });
  return await api.getChatMenuButton({});
}
