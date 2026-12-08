#!/usr/bin/env python3
"""Deterministic arithmetic for Researcher Rating V3.2 draft. No network."""
import argparse, json, math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
R = json.loads((Path(__file__).resolve().parents[1]/'references/rubric.json').read_text())

def score(position, attributes):
    weights = R['core_weights'] | R['position_weights'][position.upper()]
    missing = set(weights)-set(attributes)
    if missing: raise ValueError(f'Missing required attributes: {sorted(missing)}; no imputation.')
    if any(not isinstance(attributes[k],(float,int)) or isinstance(attributes[k],bool) or not math.isfinite(attributes[k]) or attributes[k]<0 for k in weights): raise ValueError('All weighted attributes must be finite nonnegative numbers.')
    raw = sum(Decimal(str(weights[k]))*Decimal(str(attributes[k])) for k in weights)
    ovr = raw if raw<=110 else Decimal(110)+Decimal('0.5')*(raw-110)
    return {'raw_ovr':float(raw),'ovr':float(ovr),'card_ovr':int(ovr.quantize(Decimal('1'),rounding=ROUND_HALF_UP))}

def rci(sci,difficulty):
    if not all(math.isfinite(x) and x>=0 for x in (sci,difficulty)): raise ValueError('Inputs must be finite and nonnegative.')
    return (.8*sci+.2*difficulty)/.97

def audit():
    assert math.isclose(sum(R['core_weights'].values()),.7)
    for w in R['position_weights'].values(): assert math.isclose(sum(w.values()),.3)
    assert math.isclose(rci(100,85),100)
    assert score('THY',{k:140 for k in R['core_weights']|R['position_weights']['THY']})['ovr']==125
    try: score('ENG',{})
    except ValueError: pass
    else: raise AssertionError('missing data accepted')
    # Synthetic uniform attribute profiles, unrelated to any real researcher.
    for pos, spec in R['position_weights'].items():
        for level in (60,70,80,90,100,110,140):
            result=score(pos,{k:level for k in R['core_weights']|spec})
            expected=level if level<=110 else 110+0.5*(level-110)
            assert math.isclose(result['ovr'],expected)
    print('PASS: four position weights, synthetic score profiles, no-ceiling transform, missing-data refusal and RCI normalization. No empirical validation implied.')

if __name__=='__main__':
    p=argparse.ArgumentParser(); sp=p.add_subparsers(dest='cmd',required=True)
    o=sp.add_parser('ovr'); o.add_argument('position',choices=R['position_weights']); o.add_argument('attributes',help='JSON mapping')
    q=sp.add_parser('rci'); q.add_argument('sci',type=float); q.add_argument('difficulty',type=float); q.add_argument('--version',choices=['v4','v5_trial'],default='v5_trial')
    sp.add_parser('audit'); a=p.parse_args()
    if a.cmd=='audit': audit()
    elif a.cmd=='ovr': print(json.dumps(score(a.position,json.loads(a.attributes)),indent=2))
    else: print(json.dumps({'version':a.version,'RCI':rci(a.sci,a.difficulty)},indent=2))
