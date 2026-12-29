"""A six-row control for the public Measure Ledger grid example."""
from fractions import Fraction as F
from unicodedata import normalize
from collections import Counter

# Preserve decimal text until parsing. Source rows 1..6, in their original order.
pairs=[
    (("０．５０","MW"),("5e2","kW")),
    (("620 kW",""),("0.62","MW")),
    (("40.041","kW"),("40.042","kW")),
]
def kw(row):
    reading,unit=row
    fields=normalize("NFKC",reading).split()
    if len(fields)==2:
        assert not unit
        unit=fields[1]
    return F(fields[0])*{"kW":1,"MW":1000,"W":F(1,1000)}[unit]

v=[(kw(a),kw(b)) for a,b in pairs]
assert v==[(500,500),(620,620),(F(40041,1000),F(40042,1000))]
assert sum(a==b for a,b in v)==2
assert sum(round(10*a)==round(10*b) for a,b in v)==3
assert v[-1][1]-v[-1][0]==F(1,1000)
print("exact and displayed matches",2,3)
coords=[f"T1:A{i:02}" for i in range(1,12)]+[f"T1:B{i:02}" for i in range(1,6)]+["T2:A01","T2:B02"]
edited=coords.copy()
edited[1]=edited[0]
assert len(edited)==len(coords)==18
assert Counter(coords)-Counter(edited)=={"T1:A02":1}
assert Counter(edited)-Counter(coords)=={"T1:A01":1}
assert sum([6,2,2,3,2,3])==len(coords)
s,t="100.0000000000000000001","100.0000000000000000002"
assert F(t)>F(s) and float(s)==float(t)
print("lost coordinate, extra coordinate, exact separation",coords[1],edited[1],F(t)-F(s))
