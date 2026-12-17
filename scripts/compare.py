"""Compare paired measurements. stdout is the decision, stderr the reason."""
import sys, json
from decimal import Decimal
from fractions import Fraction

def check(ok, message):
    if not ok:
        raise ValueError(message)

def number(x):
    check(type(x) in (int, Decimal) and (type(x) is int or
          (x.is_finite() and abs(x.as_tuple().exponent) <= 1000)), 'invalid score')
    return Fraction(x)

def decide(d):
    check(type(d) is dict and type(d['constraints_ok']) is bool, 'check constraints')
    if not d['constraints_ok']:
        return 'keep', 'constraint failed'
    a,b = d['before'],d['after']
    check(type(a) is list and type(b) is list and len(a)==len(b)>0, 'unpaired data')
    ids = d['before_ids']
    check(type(ids) is list and ids==d['after_ids'] and len(ids)==len(a)
          and all(type(k) is str and k.strip() for k in ids)
          and len(set(ids))==len(a), 'sample mismatch or duplicate')
    check(d['evidence'] in ('test','observed','blind'), 'unverified evidence')
    direction = d['direction']
    check(direction in ('min','max'), 'invalid direction')
    threshold = number(d.get('min_gain',0))
    check(threshold >= 0, 'negative threshold')
    sign = 1 if direction=='max' else -1
    gains = [sign*(number(y)-number(x)) for x,y in zip(a,b)]
    mean = sum(gains)/len(gains)
    if mean<=0 or mean<threshold:
        return 'keep', 'insufficient improvement'
    if min(gains)<0:
        return 'review', 'at least one regression'
    return 'adopt', 'threshold met'

if __name__=='__main__':
    try:
        with open(sys.argv[1],encoding='utf-8') as f:
            result,reason = decide(json.load(f,parse_float=Decimal))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ArithmeticError) as exc:
        result,reason = 'review',str(exc)
    print(result)
    print(reason,file=sys.stderr)
