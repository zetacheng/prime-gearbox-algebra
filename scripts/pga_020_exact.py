"""Reproducible certificates for exact sparse coefficients and chart obstructions."""
import json

from pga_012_geometry import Jets
from pga_012_lattice import Order
from pga_020_reference import dense_implicit_ratio
from pga_020_sparse import CM, Sections, ONE, ZERO, rational_chart_ratio


def emit(label, **data):
    print(json.dumps({"test": label, **data}, sort_keys=True))


def geometry_controls():
    total = 0
    for p, cubic, depth in ((3,False,3),(7,False,2),(11,False,2),(5,True,2),(11,True,2)):
        model = CM(p,cubic)
        dense = Jets(Order(p,cubic,full=False),depth)
        basis = dense.basis()
        maximum = (p**(depth-1)-1)//2
        vectors = [(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
                   (1,0,1,0),(1,1,1,0),(2,-1,0,0),(-1,1,0,-1)]
        for vector in vectors:
            ratio = model.ratio(model.from_coordinates(vector))
            section = Sections(ratio,model.P)
            sparse = section.trajectory(depth)
            whole = dense_implicit_ratio(ratio,model.a,model.b,maximum+1)
            assert sparse==[whole[(p**s-1)//2] for s in range(depth)]
            independent = dense.evaluate(vector,basis)
            converted = [dense.field.add((a,0),dense.field.mul((b,0),dense.root)) for a,b in whole]
            assert independent[1::2]==converted
            assert all(x==ZERO for x in independent[::2])
            assert sparse==[section.general_coefficient((p**s-1)//2,model.P) for s in range(depth)]
            # Dense calibration on the already obtained query values, not a speed test.
            queried = {p**s: independent[p**s] for s in range(depth)}
            _,known,_ = dense.extract(queried.__getitem__,depth)
            assert known==independent
            total += 1
    emit("geometry", map_cases=total, independent_weierstrass_and_implicit_series=True)


def long_controls():
    for p,cubic in ((3,False),(7,False),(5,True),(11,True)):
        model=CM(p,cubic)
        ratio=model.ratio(model.from_coordinates((1,1,1,0)))
        section=Sections(ratio,model.P)
        r=1000
        seq=section.trajectory(r)
        for s in (0,1,2,11,73,999):
            assert seq[s]==section.general_coefficient((p**s-1)//2,model.P)
        # Genuine endomorphism with enormous degree, encoded by a right Frobenius.
        shifted=section.trajectory(r,right_frobenius=963)
        assert shifted[:963]==[ZERO]*963 and shifted[963:]==seq[:37]
        # Shifting by actual composition for a low shift.
        actual=Sections(model.ratio(model.compose(model.from_coordinates((1,1,1,0)),
                                                 model.frobenius())),model.P)
        assert actual.trajectory(12)==section.trajectory(12,right_frobenius=1)
        left = Sections(model.ratio(model.compose(model.frobenius(),model.from_coordinates((1,1,1,0)))),
                        model.P)
        assert left.trajectory(12)==section.trajectory(12,left_frobenius=1)
        assert any(a!=b for a,b in zip(left.trajectory(12),actual.trajectory(12),strict=True))
        emit("large", p=p, cubic=cubic, query_count=r, nonzero_queries=sum(x!=ZERO for x in seq),
             full_jet_bits=(p**999).bit_length(), right_frobenius_shift=963,
             numerator_degree=len(ratio.num)-1, denominator_degree=len(ratio.den)-1)


def controls():
    model=CM(3,False)
    double=Sections(model.ratio(model.integer(2,model.identity)),model.P).trajectory(3)
    assert double==[(2,0),ZERO,(2,0)]  # [2]=[-1]+[3] with [3]=-pi²
    assert Sections(model.ratio(model.identity),model.P).trajectory(3)==[ONE,ZERO,ZERO]
    # The leading units of [p]-[1] and [1] cancel. Recover the first
    # surviving coefficient from actual generic point arithmetic.
    for p,cubic in ((3,False),(5,True)):
        curve=CM(p,cubic)
        almost_negative=curve.integer(p-1,curve.identity)
        summed=curve.plus(curve.identity,almost_negative)
        shifted=curve.compose(curve.frobenius(),curve.frobenius())
        assert summed==(shifted[0],-shifted[1])
        observed=Sections(curve.ratio(summed),curve.P).trajectory(3)
        assert observed==[ZERO,ZERO,(p-1,0)]
        before=Sections(curve.ratio(almost_negative),curve.P).trajectory(1)
        assert before==[(p-1,0)]
    # Explicit strict charts and independent truncated conjugation at the first affected term.
    for p,cubic in ((3,False),(7,False),(5,True),(11,True)):
        model=CM(p,cubic)
        field=model.field
        eta=(0,1)
        expected=field.add(field.frob(eta),field.neg(eta))
        assert expected!=ZERO
        dense=Jets(Order(p,cubic,full=False),2)
        z=dense.zero.copy()
        z[1]=z[p]=ONE
        linear=dense.scale(dense.root,dense.T)
        changed=dense.compose(z,dense.compose(linear,dense.inv(z)))
        assert changed[p]==dense.field.add(
            dense.field.negative(dense.root) if not cubic
            else dense.field.add((p-1,0),dense.field.negative(dense.root)),
            dense.field.negative(dense.root))
        # W = T/(1+T), with inverse W/(1-W), and W=T+T^p.
        for numerator,denominator in (((ONE,), (ONE,ONE)), ((ONE,)+(ZERO,)*(p-2)+(ONE,), (ONE,))):
            src = model.ratio(model.from_coordinates((1,1,1,0)))
            filtered = rational_chart_ratio(src,model.P,numerator,denominator)
            coeffs = Sections(filtered,model.P).trajectory(2)
            chart = dense.zero.copy()
            chart[1] = ONE
            if len(numerator)>1:
                chart[p] = ONE
            else:
                chart[1:] = [dense.field.reduce(((-1)**i,0)) for i in range(p)]
            old = dense.evaluate((1,1,1,0),dense.basis())
            actual = dense.compose(chart,dense.compose(old,dense.inv(chart)))
            assert [dense.field.add((a,0),dense.field.mul((b,0),dense.root)) for a,b in coeffs] == [actual[1],actual[p]]
    emit("obstructions", raw_nonadditivity_at=9, strict_chart_cases=4, cancelling_leading_unit_cases=2,
         independent_rational_chart_cases=8)


if __name__=="__main__":
    geometry_controls()
    long_controls()
    controls()
