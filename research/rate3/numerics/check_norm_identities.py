# Copied from outreach/mmx_longpair_investigation/ on 2026-10-06; only the output path changed (see ASTRA_README.md).
"""Exact polynomial checks used in the latitude-fibre argument.
These verify algebraic identities, not the bounded-sampling theorem or (H).
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as s


def mul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a*e-b*f-c*g-d*h,
            a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,
            a*h+b*g-c*f+d*e)


def norm(q):
    return sum(v*v for v in q)


def main():
    a = s.symbols('a')
    minimal = a**4-4*a*a+2
    qT = (a/2, 0, 0, (a**3-3*a)/2)
    qH = (0, (a*a-2)/2, 0, (a*a-2)/2)
    qS = ((a*a-2)/2, 0, 0, (a*a-2)/2)
    for q in (qT, qH, qS):
        assert s.rem(s.expand(norm(q)-1), minimal, a) == 0
    p = s.symbols('p0:4'); q = s.symbols('q0:4')
    assert s.expand(norm(mul(p,q))-norm(p)*norm(q)) == 0
    x,y,z = s.symbols('x y z')
    lift = (1+z,-y,x,0)
    sphere = x*x+y*y+z*z-1
    assert s.expand(norm(lift)-2*(1+z)-sphere) == 0
    scalar,b,c,d = lift
    rotated_z = (2*(b*d+scalar*c), 2*(c*d-scalar*b),
                 scalar*scalar-b*b-c*c+d*d)
    differences = [s.expand(rotated_z[i]-2*(1+z)*v)
                   for i,v in enumerate((x,y,z))]
    assert differences == [0,0,-sphere]
    split0 = p[0]**2+p[3]**2
    split1 = p[1]**2+p[2]**2
    assert s.expand(split0+split1-norm(p)) == 0
    assert s.expand(split0-split1-(p[0]**2-p[1]**2-p[2]**2+p[3]**2)) == 0
    return {
        'arithmetic': 'exact symbolic polynomial identities',
        'fixed_field_polynomial': str(minimal),
        'gate_unit_norm_checks': 3,
        'quaternion_norm_multiplicativity': True,
        'axis_lift_norm_and_rotation': True,
        'two_relative_norm_splitting': True,
        'does_not_verify': ['bounded algebraic sampling theorem',
                            'the asymptotic uniform pair bound (H)'],
    }


if __name__ == '__main__':
    result=main()
    dest=(Path(__file__).resolve().parent/'data'/'astra_longpair'/'norm_identity_checks.json')
    dest.write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
