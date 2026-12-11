"""Compare classical box filtering and direct joint-budget generation."""
import json
import platform
import tracemalloc
from itertools import product
from math import prod
from statistics import median
from time import perf_counter

from pga_017_multivariate import (
    cyclic_parameters, minimal_count, surviving_by_box, surviving_indices,
)


def profile(run):
    times=[]
    for _ in range(5):
        start=perf_counter()
        count=sum(1 for _ in run())
        times.append(perf_counter()-start)
    tracemalloc.start()
    assert sum(1 for _ in run())==count
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {"count":count,"seconds_median":median(times),"peak_python_bytes":peak}


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"platform":platform.machine()}))
    for p,levels,k in [(2,(1,1),1),(2,(1,1),2),(2,(1,)*8,4),
                       (3,(1,)*6,4),(2,(2,1,2,1,2,1),5)]:
        expected=minimal_count(p,levels,k)
        box=prod(q+(k-1)*e for q,e in [cyclic_parameters(p,n) for n in levels])
        naive=profile(lambda:surviving_by_box(p,levels,k))
        control=profile(lambda:product(*(range(p**n) for n in levels))) if k==1 else None
        direct=profile(lambda:surviving_indices(p,levels,k))
        assert naive["count"]==direct["count"]==expected
        print(json.dumps({"p":p,"levels":levels,"k":k,"box":box,"box_filter":naive,
                          "budget_generator":direct,"classical_box_no_filter":control},sort_keys=True))
