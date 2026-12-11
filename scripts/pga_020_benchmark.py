"""Matched exact benchmarks, separating conversion, setup and coefficient work."""

import json
import platform
import tracemalloc
from statistics import median
from time import perf_counter

from pga_020_reference import dense_implicit_ratio
from pga_020_sparse import CM, ONE, Sections, ZERO, get, rational_chart_ratio


def measure(run, samples=5):
    times = []
    for _ in range(samples):
        start = perf_counter()
        result = run()
        times.append(perf_counter()-start)
    tracemalloc.start()
    run()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, {"median_ms": 1000*median(times), "python_peak_bytes": peak}


def restarted(section, count):
    """Classical Cartier queries individually restarted with cached multipliers."""
    f = section.field
    out = []
    inv = [f.inv(b[0]) for b in section.denominators]
    for s in range(count):
        a = section.start
        for j in range(s):
            a = section.step(a,j % 2)
        out.append(f.mul(get(a,0),inv[s % 2]))
    return out


def emit(**row):
    print(json.dumps(row,sort_keys=True))


def main():
    emit(python=platform.python_version(),machine=platform.machine())
    for p,cubic,depth in ((3,False,4),(5,True,3),(7,False,3),(11,True,2)):
        model=CM(p,cubic)
        ratio,conversion=measure(lambda:model.ratio(model.from_coordinates((1,1,1,0))))
        setup,cold=measure(lambda:Sections(ratio,model.P))
        extent=(p**(depth-1)+1)//2

        def selected_dense():
            dense=dense_implicit_ratio(ratio,model.a,model.b,extent)
            return [dense[(p**s-1)//2] for s in range(depth)]

        baseline,dense=measure(selected_dense)
        result,sparse=measure(lambda:setup.trajectory(depth))
        assert baseline==result
        emit(case="dense_cross",p=p,cubic=cubic,r=depth,dense_slots=extent,
             conversion=conversion,precompute=cold,sparse=sparse,dense=dense)
    for p,cubic in ((3,False),(5,True),(7,False),(11,True),(19,False),(31,False)):
        model=CM(p,cubic)
        ratio,conversion=measure(lambda:model.ratio(model.from_coordinates((1,1,1,0))),3)
        section,cold=measure(lambda:Sections(ratio,model.P),3)
        clean,shared=measure(lambda:section.trajectory(48),3)
        comparison,separate=measure(lambda:restarted(section,48),3)
        assert clean==comparison
        big,long=measure(lambda:section.trajectory(2000),3)
        assert big[:48]==clean
        shifted,shifted_timing=measure(lambda:section.trajectory(2000,right_frobenius=1952),3)
        assert shifted[:1952]==[ZERO]*1952 and shifted[1952:]==clean
        emit(case="shared_digit",p=p,cubic=cubic,r=48,large_r=2000,
             ratio_degree=max(len(ratio.num),len(ratio.den))-1,conversion=conversion,precompute=cold,
             shared=shared,restarted=separate,large_sparse=long,shifted=shifted_timing,
             shared_transitions=47,restarted_transitions=1128)
    model=CM(5,True)
    ratio=model.ratio(model.from_coordinates((1,1,1,0)))
    chart,conversion=measure(lambda:rational_chart_ratio(ratio,model.P,(ONE,),(ONE,ONE)),3)
    section,cold=measure(lambda:Sections(chart,model.P),3)
    _,query=measure(lambda:section.trajectory(2000),3)
    emit(case="rational_chart",p=5,r=2000,ratio_degree=max(len(chart.num),len(chart.den))-1,
         chart_conversion=conversion,precompute=cold,sparse=query)


if __name__=="__main__":
    main()
