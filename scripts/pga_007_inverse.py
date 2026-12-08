"""Bounded exact inverse queries by least-significant-digit carry states."""
from dataclasses import dataclass
from itertools import product


def dot(row, values):
    return sum(a*b for a,b in zip(row,values,strict=True))


@dataclass(frozen=True)
class Problem:
    upper: tuple
    equalities: tuple = ()
    resources: tuple = ()
    modular: tuple = ()

    def __post_init__(self):
        if any(x < 0 for x in self.upper):
            raise ValueError("negative coordinate upper bound")
        for row,_ in (*self.equalities,*self.resources):
            if len(row) != len(self.upper):
                raise ValueError("row dimension mismatch")
        for row,_,modulus in self.modular:
            if len(row) != len(self.upper) or modulus <= 0:
                raise ValueError("invalid modular observation")

    def accepts(self, q):
        return (all(0 <= x <= u for x,u in zip(q,self.upper,strict=True))
                and all(dot(row,q) == value for row,value in self.equalities)
                and all(dot(row,q) <= cap for row,cap in self.resources)
                and all((dot(row,q)-value) % m == 0 for row,value,m in self.modular))


@dataclass(frozen=True)
class Answer:
    count: int
    witness: tuple | None
    layers: int = 0
    peak_states: int = 0
    attempts: int = 0


def brute(problem):
    count = 0
    witness = None
    for q in product(*(range(u+1) for u in problem.upper)):
        if problem.accepts(q):
            if not count:
                witness = q
            count += 1
    return Answer(count,witness)


def reconstruct(problem, p):
    """Return exact count and lexicographically least preimage; p need not be prime."""
    if p < 2:
        raise ValueError("radix must be at least two")
    r = len(problem.upper)
    bounded = [(tuple(int(i == j) for i in range(r)),u)
               for j,u in enumerate(problem.upper)]
    inequalities = bounded + list(problem.resources)
    slack_upper = [cap - sum(min(0,a)*u for a,u in zip(row,problem.upper))
                   for row,cap in inequalities]
    if any(u < 0 for u in slack_upper):
        return Answer(0,None)

    m = len(inequalities)
    rows = [(row + (0,)*m,value) for row,value in problem.equalities]
    rows += [(row+tuple(int(i==j) for i in range(m)),cap)
             for j,(row,cap) in enumerate(inequalities)]
    matrices,targets = zip(*rows) if rows else ((),())
    modular = problem.modular
    widths = (*problem.upper,*slack_upper,*(abs(v) for v in targets))
    maximum = max((*widths,1))
    layers = 1
    while maximum >= p:
        layers += 1
        maximum //= p

    # Digit edge labels are distinguished even when two labels give the same shift.
    transitions = []
    for digits in product(range(p),repeat=r+m):
        changes = tuple(dot(row,digits) for row in matrices)
        mod_changes = tuple(dot(row,digits[:r]) for row,_,_ in modular)
        transitions.append((digits[:r],changes,mod_changes))

    zero,mod_zero = (0,)*len(rows),(0,)*len(modular)
    states = {(zero,mod_zero):(1,(0,)*r)}
    peak,attempts,place = 1,0,1
    remaining = tuple(map(abs,targets))
    signs = tuple(1 if v >= 0 else -1 for v in targets)
    mod_places = tuple(1 % m for _,_,m in modular)
    for _ in range(layers):
        wanted = tuple(sign*(v%p) for sign,v in zip(signs,remaining))
        remaining = tuple(v//p for v in remaining)
        nxt = {}
        for (carry,residue),(count,witness) in states.items():
            attempts += len(transitions)
            for digits,changes,mod_changes in transitions:
                delta = tuple(x+y-z for x,y,z in zip(carry,changes,wanted))
                if any(x%p for x in delta):
                    continue
                dest = (tuple(x//p for x in delta),
                        tuple((x+y*z)%row[2] for x,y,z,row in
                              zip(residue,mod_changes,mod_places,modular)))
                candidate = tuple(x+place*y for x,y in zip(witness,digits))
                if dest in nxt:
                    old_count,old = nxt[dest]
                    nxt[dest] = old_count+count,min(candidate,old)
                else:
                    nxt[dest] = count,candidate
        states = nxt
        peak = max(peak,len(states))
        place *= p
        mod_places = tuple(z*p % row[2] for z,row in zip(mod_places,modular))
    goal = (zero,tuple(value%m for _,value,m in modular))
    count,witness = states.get(goal,(0,None))
    return Answer(count,witness,layers,peak,attempts)
