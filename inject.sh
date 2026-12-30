#!/data/data/com.termux/files/usr/bin/bash
set -e

PKG="com.activision.callofduty.shooter"
SCRIPT="$(dirname "$0")/codm_cheat.js"
FRIDA_SERVER="/data/local/tmp/frida-server"

echo "=== CODM Injector ==="

if ! su -c "id" 2>/dev/null | grep -q "uid=0"; then
    echo "[!] root required"
    exit 1
fi

if [ ! -f "$FRIDA_SERVER" ]; then
    echo "[!] frida-server missing at $FRIDA_SERVER"
    exit 1
fi

if ! su -c "pidof frida-server" >/dev/null 2>&1; then
    echo "[*] starting frida-server..."
    su -c "$FRIDA_SERVER &" &
    sleep 2
fi

if ! su -c "pidof $PKG" >/dev/null 2>&1; then
    echo "[*] launching $PKG..."
    su -c "monkey -p $PKG 1" &
    sleep 12
fi

echo "[*] injecting codm_cheat.js..."
frida -U -n "$PKG" -l "$SCRIPT" --no-pause

echo "[+] done"
