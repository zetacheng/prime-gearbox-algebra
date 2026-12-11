"""Exact gate numerators in Z[zeta_8], where zeta_8**4 = -1."""

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def phase(a, power):
    result = [0]*4
    for i, value in enumerate(a):
        quotient, remainder = divmod(i+power, 4)
        result[remainder] = -value if quotient%2 else value
    return tuple(result)


def edges(gate, state):
    name, *bits = gate
    x = 1 << bits[0]
    if name == "H":
        a = state & ~x
        return [(a, 0), (a | x, 4 if state & x else 0)]
    if name == "T":
        return [(state, 1 if state & x else 0)]
    if name == "S":
        return [(state, 2 if state & x else 0)]
    if name == "Z":
        return [(state, 4 if state & x else 0)]
    if name == "X":
        return [(state ^ x, 0)]
    if name == "CX":
        return [(state ^ (1 << bits[1]) if state & x else state, 0)]
    if name == "CCX":
        controls = state & x and state & (1 << bits[1])
        return [(state ^ (1 << bits[2]) if controls else state, 0)]
    raise ValueError(f"unknown gate {name}")


def numerator(circuit, source, target, modulus=None):
    """Compute an amplitude as a numerator and the Hadamard denominator exponent."""
    layer = {source: ONE}
    h = 0
    for gate in circuit:
        h += gate[0] == "H"
        successor = {}
        for state, value in layer.items():
            for destination, power in edges(gate, state):
                b = phase(value, power)
                a = successor.get(destination, ZERO)
                new = tuple(x+y for x, y in zip(a, b, strict=True))
                if modulus is not None:
                    new = tuple(x%modulus for x in new)
                if any(new):
                    successor[destination] = new
                else:
                    successor.pop(destination, None)
        layer = successor
    return layer.get(target, ZERO), h


def center(residues, modulus, h):
    if modulus <= 0 or modulus*modulus <= 1 << (h+2):
        raise ValueError("coefficient separation bound is not satisfied")
    candidate = tuple((x+modulus//2)%modulus-modulus//2 for x in residues)
    if sum(x*x for x in candidate) > 1 << h:
        raise ValueError("residues violate the certified norm-energy bound")
    return candidate


def lambda_depth(value):
    """Compute the exact 1-zeta_8 ideal depth of a nonzero numerator."""
    if value == ZERO:
        return None
    depth = 0
    a, b, c, d = value
    while (a-b-c-d) % 2 == 0:
        first = (a-b-c-d)//2
        a, b, c, d = first, first+b, first+b+c, first+b+c+d
        depth += 1
    return depth


def crt_columns(images):
    """Combine residues using coprime moduli whose product is the returned modulus."""
    value = ZERO
    modulus = 1
    for q, coordinates in images:
        inverse = pow(modulus, -1, q)
        value = tuple(a+modulus*((b-a)*inverse % q)
                      for a, b in zip(value, coordinates, strict=True))
        modulus *= q
    return value, modulus


def divisible_from_residue(residues, bits, depth):
    """Decide numerator divisibility by (1-zeta_8)^depth from a dyadic image."""
    if bits < 0 or not 0 <= depth <= 4*bits:
        raise ValueError("insufficient coefficientwise dyadic precision")
    v = lambda_depth(tuple(x % (1 << bits) for x in residues))
    return v is None or v >= depth
