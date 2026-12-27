# AFTERGLOW 2.0 — Pune × Solapur

A fresh static browser-game frontend for Omm and Saniyaa.

## Deploy on Vercel
Import this repository into Vercel. Select the **Other** framework preset. Leave Build Command and Output Directory empty. The app is served from the root `index.html`.

## Multiplayer
The frontend connects to the existing WebSocket service at `wss://afterglow-multiplayer.onrender.com`. Create a private room on one device and join with its six-character room code on the second device.

## Prototype scope
This is an early 3D prototype, not a finished AAA game. It includes a third-person follow camera, mobile joystick, jump, crouch, sprint, wave, private two-player rooms, movement synchronization, and shared bond/memory events. Three.js loads from a CDN, so an internet connection is required.
