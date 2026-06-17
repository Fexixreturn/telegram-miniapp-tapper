# Telegram Mini App — Tap-to-Earn (demo)

A complete **tap-to-earn** Telegram Mini App (like Notcoin / Hamster Kombat style), built as a
single static page with the Telegram WebApp SDK. Works inside Telegram and in a browser.

**Live demo:** open [@tapalabot](https://t.me/tapalabot) in Telegram (menu button → 🎮 Играть),
or [fenix-tapper-az41.surge.sh](https://fenix-tapper-az41.surge.sh) in a browser.

## Features (the pillars real tap-to-earn projects pay for)
- 🪙 **Tap** — animated coin, floating `+N`, energy with regen, **Multitap upgrade**, leagues (Bronze→Diamond)
- 📋 **Tasks** — subscribe-to-channel / join-chat quests → rewards (drives project subscribers)
- 👥 **Referrals** — invite link `t.me/<bot>?start=ref_<id>`, bonus per friend (viral growth)
- 🎁 **Daily reward** — growing streak (retention)
- Telegram WebApp: theme, **haptic feedback**, user greeting, expand
- State persisted in `localStorage`

## Stack
Vanilla HTML/CSS/JS · Telegram WebApp SDK · Python launcher bot (long-poll, `setChatMenuButton` web_app)

## Run
- Frontend: host `index.html` on any static host (surge/GitHub Pages).
- Bot: set `BOT_TOKEN`, run `bot.py` (sends a web_app button + handles `start=ref_` referrals).

Built by [Fexixreturn](https://github.com/Fexixreturn) — Telegram bots & mini-apps for crypto
projects. Paid in USDT. Full services: [fenix-services-az41.surge.sh](https://fenix-services-az41.surge.sh)
