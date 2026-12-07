#!/usr/bin/env bash
# One-time setup of Claude's paper bot on an Ubuntu/Debian server (e.g. a DigitalOcean droplet).
# Run as root:  curl -fsSLo setup.sh https://raw.githubusercontent.com/bseibert2011/crypto-bot/main/deploy/setup.sh && sudo bash setup.sh
# Safe to run again. It lives in its own user and folder and does not touch anything else on the server.
set -euo pipefail

REPO_SSH="git@github.com:bseibert2011/crypto-bot.git"
DIR=/opt/claude-crypto-bot
USER_NAME=claudebot
SERVICE=claude-crypto-bot

[ "$(id -u)" -eq 0 ] || { echo "Please run with sudo (or as root)."; exit 1; }

echo "== Installing git and Python"
apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq git python3 python3-venv >/dev/null

echo "== Creating user $USER_NAME"
id "$USER_NAME" >/dev/null 2>&1 || useradd --system --create-home --shell /bin/bash "$USER_NAME"
HOME_DIR=$(getent passwd "$USER_NAME" | cut -d: -f6)
sudo -u "$USER_NAME" mkdir -p "$HOME_DIR/.ssh"
chmod 700 "$HOME_DIR/.ssh"
KEY="$HOME_DIR/.ssh/id_ed25519"
[ -f "$KEY" ] || sudo -u "$USER_NAME" ssh-keygen -q -t ed25519 -N "" -C "claude-crypto-bot@$(hostname)" -f "$KEY"
sudo -u "$USER_NAME" bash -c "ssh-keyscan -q github.com >> '$HOME_DIR/.ssh/known_hosts' 2>/dev/null; sort -u -o '$HOME_DIR/.ssh/known_hosts' '$HOME_DIR/.ssh/known_hosts'"

can_push() { sudo -u "$USER_NAME" git ls-remote "$REPO_SSH" >/dev/null 2>&1; }
if ! can_push; then
  echo
  echo "== One manual step: let this server save the bot's books to GitHub"
  echo "1. Open https://github.com/bseibert2011/crypto-bot/settings/keys/new"
  echo "2. Title: claude-bot-server    Key: paste the line below"
  echo "3. Tick 'Allow write access', then click 'Add key'"
  echo
  cat "$KEY.pub"
  echo
  until can_push; do
    read -r -p "Press Enter once the key is added... " < /dev/tty
    can_push || echo "GitHub doesn't accept the key yet. Check it was pasted whole and write access is ticked."
  done
fi
echo "== GitHub access OK"

if [ ! -d "$DIR/.git" ]; then
  mkdir -p "$DIR" && chown "$USER_NAME:$USER_NAME" "$DIR"
  sudo -u "$USER_NAME" git clone -q "$REPO_SSH" "$DIR"
else
  systemctl stop $SERVICE 2>/dev/null || true     # pause the bot while its code updates; restarted below
  sudo -u "$USER_NAME" git -C "$DIR" pull -q --rebase --autostash
fi
sudo -u "$USER_NAME" git -C "$DIR" config user.name "claude-bot-server"
sudo -u "$USER_NAME" git -C "$DIR" config user.email "claude-bot-server@users.noreply.github.com"

echo "== Python packages"
sudo -u "$USER_NAME" python3 -m venv "$DIR/.venv"
sudo -u "$USER_NAME" "$DIR/.venv/bin/pip" install -q -r "$DIR/requirements.txt"

echo "== Checking Alpaca price data is reachable"
sudo -u "$USER_NAME" bash -c "cd '$DIR' && .venv/bin/python -c 'from bot.data import AlpacaData; q=AlpacaData().latest_quotes([\"BTC/USD\"]); assert q, \"no quote\"; print(\"BTC bid\", q[\"BTC/USD\"][\"bp\"])'"

echo "== Installing the always-on service"
cat > /etc/systemd/system/$SERVICE.service <<EOF
[Unit]
Description=Claude paper crypto bot (real-time runner)
After=network-online.target
Wants=network-online.target

[Service]
User=$USER_NAME
WorkingDirectory=$DIR
ExecStart=$DIR/.venv/bin/python -u -m bot.live
Restart=always
RestartSec=30
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
EOF
cat > /etc/systemd/system/$SERVICE-dashboard.service <<EOF
[Unit]
Description=Claude crypto bot live dashboard (read-only, port 8080)
After=network-online.target
Wants=network-online.target

[Service]
User=$USER_NAME
WorkingDirectory=$DIR
ExecStart=$DIR/.venv/bin/python -u -m bot.dashboard
Restart=always
RestartSec=10
Environment=PYTHONUNBUFFERED=1 DASH_PORT=8080

[Install]
WantedBy=multi-user.target
EOF
cat > /etc/systemd/system/$SERVICE-lab.service <<EOF
[Unit]
Description=Claude crypto bot strategy lab (play money, separate from the contest bot)
After=network-online.target
Wants=network-online.target

[Service]
User=$USER_NAME
WorkingDirectory=$DIR
ExecStart=$DIR/.venv/bin/python -u -m bot.lab.live
Restart=always
RestartSec=30
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
EOF
if command -v ufw >/dev/null && ufw status | grep -q "Status: active"; then ufw allow 8080/tcp >/dev/null; fi
systemctl daemon-reload
systemctl enable $SERVICE $SERVICE-dashboard $SERVICE-lab >/dev/null 2>&1
systemctl restart $SERVICE $SERVICE-dashboard $SERVICE-lab     # picks up any new code
sleep 20
systemctl --no-pager --lines=5 status $SERVICE || true
systemctl --no-pager --lines=3 status $SERVICE-dashboard || true
systemctl --no-pager --lines=3 status $SERVICE-lab || true
IP=$(curl -fs -m 3 http://169.254.169.254/metadata/v1/interfaces/public/0/ipv4/address || hostname -I | awk '{print $1}')

echo
echo "Done. Claude's bot now runs 24/7 on this server (paper money)."
echo "  Dashboard:     http://$IP:8080"
echo "  Live log:      journalctl -u $SERVICE -f"
echo "  Lab log:       journalctl -u $SERVICE-lab -f"
echo "  Stop / start:  systemctl stop $SERVICE  /  systemctl start $SERVICE"
echo "  Update:        run this setup script again (safe to repeat)"
