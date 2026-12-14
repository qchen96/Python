#!/usr/bin/env bash
# Lab 6.3: turn an Ubuntu EC2 instance into an ML web server, in one command.
#
#   Internet --> port 80 --> Nginx --> 127.0.0.1:8000 --> gunicorn (2 workers) --> app.py (Flask)
#
# Copy the ml_service and deploy folders to your home folder on the server, then run:
#     bash ~/deploy/setup_server.sh
# Running it again is safe: it updates the code and restarts the service.
#
# A server that already hosts other sites (for example the one built in the "AWS Cloud Computer"
# tutorial, with a home page and an API on port 8000) needs its own web name and a free port:
#     ML_DOMAIN=jsmith-ml.duckdns.org ML_PORT=8001 bash ~/deploy/setup_server.sh
set -euo pipefail

DEPLOY_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"     # this folder, wherever it was copied
if [ -d "$HOME/nwt/ml_service" ]; then APP_DIR="$HOME/nwt/ml_service"; else APP_DIR="$HOME/ml_service"; fi
SERVICE=ml-service
USER_NAME="$(whoami)"
PORT="${ML_PORT:-8000}"
DOMAIN="${ML_DOMAIN:-}"
SELF="${DEPLOY_DIR/#$HOME/\~}/setup_server.sh"                 # how to run this script again, for the messages

if [ ! -f "$APP_DIR/app.py" ]; then
    echo "Cannot find $APP_DIR/app.py. Copy the ml_service folder to ~/nwt (Tutorial 0) or to your home folder (Lab 6.3) first."
    exit 1
fi

# Do not take over a server that already serves something else.
if ss -tln | grep -q "127.0.0.1:$PORT " && ! systemctl is-active --quiet $SERVICE; then
    echo "Port $PORT is already used by another program on this server. Choose a free one, for example:"
    echo "    ML_PORT=8001 bash $SELF"
    exit 1
fi
if [ -z "$DOMAIN" ] && [ -d /etc/nginx/sites-enabled ]; then
    others=$(ls /etc/nginx/sites-enabled | grep -v -x -e default -e $SERVICE | paste -sd, - | sed 's/,/, /g' || true)
    custom_home=$(grep -L "Welcome to nginx" /var/www/html/index.html 2>/dev/null || true)
    if [ -n "$others" ] || [ -n "$custom_home" ]; then
        echo "Nginx on this server already serves other sites (${others:-a home page}). Give the ML service"
        echo "its own web name (Tutorial 0, Lab 0.6, or Tutorial 6, Lab 6.7) and run, for example:"
        echo "    ML_DOMAIN=ml.<your name>.duckdns.org ML_PORT=8001 bash $SELF"
        exit 1
    fi
fi

echo "== 1/6  Installing Python tools and Nginx (about a minute)"
APT="sudo env DEBIAN_FRONTEND=noninteractive NEEDRESTART_MODE=a apt-get"
$APT update -qq
$APT install -y -qq python3-venv python3-pip nginx curl > /dev/null 2>&1

echo "== 2/6  Creating a virtual environment and installing the Python packages"
python3 -m venv "$APP_DIR/venv"
"$APP_DIR/venv/bin/pip" install --quiet --upgrade pip
"$APP_DIR/venv/bin/pip" install --quiet -r "$DEPLOY_DIR/requirements.txt"
"$APP_DIR/venv/bin/pip" list 2>/dev/null | grep -iE "^(flask|scikit-learn|gunicorn) " | sed "s/^/   /"

echo "== 3/6  Training the models ON THE SERVER (so they match its scikit-learn version)"
cd "$APP_DIR"
venv/bin/python train_models.py
if [ -f train_my_model.py ]; then venv/bin/python train_my_model.py; fi

echo "== 4/6  Installing the systemd service '$SERVICE' on 127.0.0.1:$PORT (starts at boot, restarts after a crash)"
sed -e "s|__USER__|$USER_NAME|g" -e "s|__APP_DIR__|$APP_DIR|g" -e "s|__PORT__|$PORT|g" "$DEPLOY_DIR/ml-service.service" \
    | sudo tee /etc/systemd/system/$SERVICE.service > /dev/null
sudo systemctl daemon-reload
sudo systemctl enable --now $SERVICE > /dev/null 2>&1
sudo systemctl restart $SERVICE

echo "== 5/6  Configuring Nginx as the front door on port 80"
if [ -n "$DOMAIN" ]; then
    LISTEN="listen 80;";                 NAME="$DOMAIN"      # one site among others, chosen by its name
else
    LISTEN="listen 80 default_server;";  NAME="_"            # the only site: any name or IP address
    sudo rm -f /etc/nginx/sites-enabled/default
fi
sed -e "s|__LISTEN__|$LISTEN|" -e "s|__SERVER_NAME__|$NAME|" -e "s|__PORT__|$PORT|g" "$DEPLOY_DIR/nginx-ml-service.conf" \
    | sudo tee /etc/nginx/sites-available/$SERVICE > /dev/null
sudo ln -sf /etc/nginx/sites-available/$SERVICE /etc/nginx/sites-enabled/$SERVICE
sudo nginx -t -q
sudo systemctl reload nginx

echo "== 6/6  Checking"
for i in $(seq 20); do
    if curl -s -o /dev/null "http://127.0.0.1:$PORT/api/health"; then break; fi
    sleep 1
done
echo "   gunicorn : $(curl -s "http://127.0.0.1:$PORT/api/health")"
echo "   nginx    : $(curl -s -H "Host: ${DOMAIN:-localhost}" http://127.0.0.1/api/health)"
TOKEN=$(curl -s -X PUT http://169.254.169.254/latest/api/token -H "X-aws-ec2-metadata-token-ttl-seconds: 60" || true)
PUBLIC_IP=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/public-ipv4 || true)
echo
echo "Done. Open  http://${DOMAIN:-${PUBLIC_IP:-<your-public-IP>}}/  on any computer or phone."
