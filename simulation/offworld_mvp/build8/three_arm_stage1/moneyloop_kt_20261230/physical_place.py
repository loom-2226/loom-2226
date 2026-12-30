"""PLACEHOLDER physical burden: same public propulsion quotes as the project selector."""
from pathlib import Path
from decimal import Decimal as D,localcontext
import json
H=Path(__file__).resolve().parent
SET=json.loads((H/'physical_place_settings.json').read_text())
QUOTES={}
def enabled(spec,key):return spec.get('physical_place',{}).get(key,SET['switches_default'][key])
def burden(body,year):
    r=QUOTES[str(year)][body]
    return (D(r['departure_delta_v'])+D(r['arrival_delta_v']))/D(r['exhaust_velocity'])
def pull(body,year):
    with localcontext() as c:
        c.prec=80
        return (-D(SET['arrival_sensitivity'])*burden(body,year)).exp()
def freight(body,year):
    with localcontext() as c:
        c.prec=80
        return (D(SET['freight_coefficient'])*(burden(body,year).exp()-1)).quantize(D(1).scaleb(-SET['freight_decimal_places']))
ACCOUNT='place:transport'
