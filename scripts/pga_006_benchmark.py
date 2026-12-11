"""Public research baselines, timing and allocations are separate measurements."""
from collections import Counter
from random import Random
import statistics
import time
import tracemalloc

from pga_006_exact import Curve, MODELS
from pga_006_log_digit import classical_log_unit, log_unit


class MeasuredCurve(Curve):
    def __init__(self, model, p):
        super().__init__(model,p)
        self.count = Counter()

    def plus(self,P,Q):
        if P is not None and Q is not None:
            self.count["double" if P == Q else "add"] += 1
        return super().plus(P,Q)

    def mul(self,a,b):
        self.count["square" if a == b else "multiply"] += 1
        return super().mul(a,b)

    def divide(self,a,b):
        self.count["invert"] += 1
        return super().divide(a,b)


def signed(curve,n,P,width):
    digits = []
    limit = 1 << width
    while n:
        digit = 0
        if n % 2:
            digit = n % limit
            if digit >= limit//2:
                digit -= limit
        digits.append(digit)
        n = (n-digit)//2
    table = {1:P}
    if width > 2:
        double = curve.plus(P,P)
        for k in range(3,limit//2,2):
            table[k] = curve.plus(table[k-2],double)
    result = None
    for digit in reversed(digits):
        result = curve.plus(result,result)
        if digit:
            point = table[abs(digit)]
            result = curve.plus(result,point if digit > 0 else curve.scalar(-1,point))
    return result


def measured(function):
    samples = []
    for _ in range(11):
        start = time.perf_counter_ns()
        value = function()
        samples.append(time.perf_counter_ns()-start)
    tracemalloc.start()
    assert value == function()
    _,peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return value,round(statistics.median(samples)/1000,1),peak


def main():
    print("Times median µs, peak traced Python bytes, cold tables per call")
    for p,h,j in ((3,1,31),(3,3,1023),(3,3,32767),(11,4,31)):
        base = measured(lambda:classical_log_unit(j,p,h))
        digit = measured(lambda:log_unit(j,p,h))
        assert base[0] == digit[0]
        print("log p,h,j",p,h,j,"binomial/digit",base,digit)
    rng = Random(6007)
    for name,p in (("CM(-4)",101),("non-CM 1",1009)):
        model = MODELS[name]
        P = next(x for x in Curve(model,p).points() if x and x[1] != (0,0))
        for n in (31,rng.getrandbits(128) | (1 << 127)):
            curve = MeasuredCurve(model,p)
            base = curve.scalar(n,P)
            for width in (1,2,4):
                curve.count.clear()
                f = lambda:curve.scalar(n,P) if width == 1 else signed(curve,n,P,width)
                assert base == f()
                counts = dict(sorted(curve.count.items()))
                _,runtime,peak = measured(f)
                print(name,p,"P",P,"scalar",n,"method",width,counts,runtime,peak)


if __name__ == "__main__":
    main()
