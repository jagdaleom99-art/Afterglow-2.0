# AFTERGLOW Local Co-op Android Host (prototype)

This Android companion app starts a small WebSocket host on the phone's local network.

## Current prototype behavior
- **Start Local World** starts a WebSocket server on port 8765 and opens the game in an Android WebView on the host phone.
- **Join Partner's World** opens the game on a second phone and connects to the host phone's LAN IPv4 address.
- The browser game selects local WebSocket mode with `?coop=local&host=<host-ip>`.
- Without `coop=local`, the existing Render Internet Co-op connection remains unchanged.

## Build
Open the `android-host` folder in Android Studio, allow Gradle sync, then Build > Build APK(s). The app build is automated through the repository's GitHub Actions workflow. Device testing is still pending.

## Important limitation
This first foundation is **not yet an offline-ready release**. The game page and Three.js currently load from Vercel/CDN, so both phones still need internet access to load the game assets, even though player synchronization travels over the local Wi-Fi/hotspot. Bundling the game and Three.js locally is required before true no-internet play.

Both phones must have the companion app installed and be on the same Wi-Fi/hotspot. On the host phone tap Start Local World. On the second phone enter the host IP shown on the host screen and tap Join Partner's World.
