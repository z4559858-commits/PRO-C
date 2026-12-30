Call of Duty Mobile Cheat Pack
==============================
Target: com.activision.callofduty.shooter (Unity IL2CPP)

Features:
  - Speed (get_speed hook ×2.5)
  - Aimbot (FOV 180, smooth 0.35)
  - Wallhack (bypass isVisible)
  - Shoot through walls (bypass Raycast)

Setup (Termux + root):
  1. pkg install -y python android-tools
  2. pip install frida-tools pyyaml
  3. wget frida-server arm64 → /data/local/tmp/
  4. su -c "/data/local/tmp/frida-server &"

Run:
  1. Open CODM (dummy account)
  2. Enter Training / MP Offline
  3. cd to pack
  4. bash inject.sh

Offsets:
  Update config.yaml + codm_cheat.js per CODM version.

Warnings:
  - Tencent GCloud anti-cheat is aggressive
  - Dummy account only
  - Ranked = permanent ban
