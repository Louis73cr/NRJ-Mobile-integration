"""Constantes de l'intégration NRJ Mobile / Auchan Télécom."""
from datetime import timedelta

DOMAIN = "nrjmobile"

CONF_USERNAME = "username"
CONF_PASSWORD = "password"
CONF_BRAND = "brand"

# Conso mise à jour lentement côté opérateur ; token ~5 min -> on ré-auth à chaque cycle.
SCAN_INTERVAL = timedelta(minutes=30)
