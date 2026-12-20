#!/bin/sh
# Jour de la sortie : sh tools/sortie.sh 2.4.1 2027-01-12
# Reprend les pages telles qu'elles sont en ligne, puis relance prochaine.py avec le vrai numéro et le vrai jour.
# Ne publie rien : relire, puis commit et push à la main.
set -e
cd "$(dirname "$0")/.."
[ $# -eq 2 ] || { echo "usage : sh tools/sortie.sh <version> <AAAA-MM-JJ>"; exit 1; }
git fetch -q origin main
git checkout origin/main -- changelog features compare index.html llms.txt press privacy privacy.html tools/build_changelog.py \
  shared/home.css src/PhoneFrame.js src/PhoneFrame.jsx shared/i18n.js shared/i18n-boot.js shared/i18n-data.js shared/i18n
python3 tools/titre_fonctions.py
python3 tools/comparatif.py
python3 tools/prochaine.py "$1" "$2"
python3 tools/booking_241.py "$1"
# shared/screens-i18n.js connaît les écrans de Pulse Booking depuis sa version 26
perl -pi -e 's/screens-i18n\.js\?v=25/screens-i18n.js?v=26/' index.html features/index.html changelog/index.html
