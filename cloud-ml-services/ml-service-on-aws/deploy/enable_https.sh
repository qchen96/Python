#!/usr/bin/env bash
# Lab 6.7 (optional): HTTPS with a free domain name and a free Let's Encrypt certificate.
#
# Before you run it:
#   1. Get a free name such as myml.duckdns.org at https://www.duckdns.org and point it at your
#      instance's public IP address.
#   2. In the EC2 security group, allow inbound TCP port 443 from anywhere.
# Then run:   bash ~/deploy/enable_https.sh myml.duckdns.org you@pace.edu
set -euo pipefail
DOMAIN="${1:?Usage: enable_https.sh <domain> <email>}"
EMAIL="${2:?Usage: enable_https.sh <domain> <email>}"

echo "== Checking that $DOMAIN points at this server"
TOKEN=$(curl -s -X PUT http://169.254.169.254/latest/api/token -H "X-aws-ec2-metadata-token-ttl-seconds: 60")
MY_IP=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/public-ipv4)
DNS_IP=$(getent hosts "$DOMAIN" | awk '{print $1}' | head -1)
if [ "$MY_IP" != "$DNS_IP" ]; then
    echo "$DOMAIN points at '${DNS_IP:-nothing}', but this server is $MY_IP. Fix that at duckdns.org first."
    exit 1
fi

echo "== Installing certbot and asking Let's Encrypt for a certificate"
sudo apt-get install -y -qq certbot python3-certbot-nginx > /dev/null
sudo sed -i "s/server_name _;/server_name $DOMAIN;/" /etc/nginx/sites-available/ml-service
sudo nginx -t -q && sudo systemctl reload nginx
sudo certbot --nginx -d "$DOMAIN" --non-interactive --agree-tos -m "$EMAIL" --redirect

echo "Done. Open https://$DOMAIN/  (http:// now redirects to https://)"
