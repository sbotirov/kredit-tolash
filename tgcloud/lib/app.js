// Shared bot constants. APP_URL is the Mini App address printed by `npx tgcloud push`.
export const APP_URL = 'https://app9107607820.tgcloud.ai/';
export const OPEN_TEXT = 'Ochish';

// Inline / menu button that opens the Mini App inside Telegram.
export const openAppButton = { text: OPEN_TEXT, web_app: { url: APP_URL } };
