#!/bin/bash
# Registers sync.sh with launchd: runs at login and every 15 minutes.
# Remove with: launchctl bootout gui/$(id -u)/com.jaysonkhan.sync && rm ~/Library/LaunchAgents/com.jaysonkhan.sync.plist
set -e
SCRIPT="$(cd "$(dirname "$0")" && pwd)/sync.sh"
PLIST="$HOME/Library/LaunchAgents/com.jaysonkhan.sync.plist"
chmod +x "$SCRIPT"
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"

cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.jaysonkhan.sync</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$SCRIPT</string></array>
  <key>StartInterval</key><integer>900</integer>
  <key>RunAtLoad</key><true/>
  <key>StandardErrorPath</key><string>$HOME/Library/Logs/jaysonkhan-sync.log</string>
  <key>EnvironmentVariables</key><dict><key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string></dict>
</dict>
</plist>
EOF

launchctl bootout "gui/$(id -u)/com.jaysonkhan.sync" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
echo "O'rnatildi: har 15 daqiqada sinxron. Log: ~/Library/Logs/jaysonkhan-sync.log"
