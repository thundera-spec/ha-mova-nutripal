DOMAIN = "mova_nutripal"
MODEL = "mova.feeder.q2503"
# DISCOVERY BUILD (PF10A): also accept any other MOVA feeder model string
# (e.g. the PF10 Pro / PF10A, whose cloud model string is not yet known) so
# discovery succeeds and the real model string lands in the HA log.
MODEL_PREFIX = "mova.feeder."
# DISCOVERY BUILD (PF10A): target account is on the Singapore MOVA cloud.
# Upstream hardcodes country="eu" in api.py.
COUNTRY = "sg"
DEFAULTS = {"target": 100, "portion_weight": 9.0, "threshold": 5, "max_complement": 3, "manual_enabled": False, "auto_calibration": True}
