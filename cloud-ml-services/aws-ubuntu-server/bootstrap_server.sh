#!/usr/bin/env bash
# Lab 0.4: prepare a fresh Ubuntu server for the Networking and Web Technologies labs, in one command.
#
#   - updates Ubuntu and installs Python's venv, git, curl, tmux and unzip
#   - adds a 2 GB swap file (a t3.micro has only 1 GB of memory)
#   - creates ~/nwt/.venv with requests, pytest, flask, flask-sqlalchemy, scikit-learn, gunicorn
#   - runs check_labs.py, which runs the labs of Tutorials 1 to 5 found in ~/nwt
#
# Copy your nwt folders (sockets, web-apis, flask, rest, ml_service, deploy) and this folder's two files
# to ~/nwt on the server, then run:   bash ~/nwt/bootstrap_server.sh
# Running it again is safe.
set -euo pipefail
NWT="$HOME/nwt"

echo "== 1/4  Updating Ubuntu and installing tools (2 to 4 minutes the first time)"
APT="sudo env DEBIAN_FRONTEND=noninteractive NEEDRESTART_MODE=a apt-get"       # no questions, no restart report
$APT update -qq
$APT upgrade -y -qq > /dev/null 2>&1
$APT install -y -qq python3-venv python3-pip git curl tmux unzip > /dev/null 2>&1
echo "   $(lsb_release -ds), $(python3 --version)"

echo "== 2/4  Adding a 2 GB swap file (extra memory on disk, for installs on small servers)"
if [ ! -f /swapfile ]; then
    sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile
    sudo mkswap -q /swapfile && sudo swapon /swapfile
    echo "/swapfile none swap sw 0 0" | sudo tee -a /etc/fstab > /dev/null
fi
free -h | awk 'NR==1 || /Mem|Swap/' | sed "s/^/   /"

echo "== 3/4  Creating the course virtual environment ~/nwt/.venv"
mkdir -p "$NWT"
python3 -m venv "$NWT/.venv"
"$NWT/.venv/bin/pip" install --quiet --upgrade pip
"$NWT/.venv/bin/pip" install --quiet requests pytest flask flask-sqlalchemy scikit-learn gunicorn
"$NWT/.venv/bin/pip" list 2>/dev/null | grep -iE "^(requests|pytest|flask|flask-sqlalchemy|scikit-learn|gunicorn) " | sed "s/^/   /"
grep -q "nwt/.venv/bin/activate" "$HOME/.bashrc" || \
    echo 'source ~/nwt/.venv/bin/activate   # the course environment (Tutorial 0)' >> "$HOME/.bashrc"

echo "== 4/4  Running the labs of Tutorials 1 to 5 that are in ~/nwt"
"$NWT/.venv/bin/python" "$NWT/check_labs.py" "$NWT"
echo
echo "Done. Log out and in again: your prompt starts with (.venv) and python is the course Python."
