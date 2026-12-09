"""Identical-input/output ordered evaluation and bounded inverse queries."""
from itertools import product
from time import perf_counter_ns
from statistics import median
import tracemalloc
from pga_010_ordered import normal_runs, run_product, word_product, word_signature


def timing(f,repeats=5):
    times=[]
    for _ in range(repeats):
        start=perf_counter_ns()
        result=f()
        times.append(perf_counter_ns()-start)
    tracemalloc.start()
    assert result==f()
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result,(round(median(times)/1000,2),peak)


def main():
    print("median microseconds, traced bytes, identical query")
    for m in (1,40,400,4000):
        encode=lambda:[(i%2,2**(i%6)) for i in range(m)]
        encoded,prep=timing(encode)
        x,ordinary=timing(lambda:run_product(encoded,-1,-7))
        y,reduced=timing(lambda:normal_runs(encoded,-1,-7)[0])
        assert x==y
        print("runs",m,"expanded",sum(n for _,n in encoded),"bits",max(abs(t).bit_length() for t in x),
              "input construction",prep,"run binary",ordinary,"signature",reduced)
    for length in (0,8,12):
        target=normal_runs([(0,length//2),(1,length-length//2)],-1,-7)[0]
        a,ref=timing(lambda:sum(word_product(w,-1,-7)==target
                                for w in product(range(2),repeat=length)),3)
        b,opt=timing(lambda:word_signature(target,7,length))
        assert a==b
        print("inverse",length,"count",a,"enumeration",ref,"signed binomial",opt)
    # Already-normalized scalar input: ordinary direct computation is optimal.
    a,ref=timing(lambda:(-1)**8)
    b,opt=timing(lambda:normal_runs([(0,16)],-1,-7)[0][0])
    assert a==b
    print("identical fixed scalar run query: direct power/signature",ref,opt)


if __name__=="__main__":
    main()
