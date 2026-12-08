"""Fixed-precision coefficient of the actual j=1728 elliptic logarithm."""
from math import comb


def factorial_data(n, p, modulus, prefix):
    value, order = 1, 0
    while n:
        blocks, remainder = divmod(n, modulus)
        value = value * pow(prefix[-1], blocks % 2, modulus) * prefix[remainder] % modulus
        n //= p
        order += n
    return order, value


def odd_part(n, p):
    order = 0
    while n % p == 0:
        order += 1
        n //= p
    return order,n


def log_unit(j, p, h, a=-1):
    """At degree 4*j+1, in u=1/sqrt(x), p odd, a a p-unit."""
    assert j >= 0 and h > 0 and p > 2 and a % p
    modulus = p**h
    prefix = [1]
    for i in range(1, modulus):
        prefix.append(prefix[-1]*i % modulus if i % p else prefix[-1])
    v,unit = factorial_data(j,p,modulus,prefix)
    v2,unit2 = factorial_data(2*j,p,modulus,prefix)
    s,n = odd_part(4*j+1,p)
    result = unit2 * pow(unit*unit*n,-1,modulus)
    result *= pow(-a * pow(4,-1,modulus),j,modulus)
    return v2-2*v-s,result % modulus


def classical_log_unit(j,p,h,a=-1):
    modulus = p**h
    v,b = odd_part(comb(2*j,j),p)
    s,n = odd_part(4*j+1,p)
    return v-s, b*pow(n,-1,modulus)*pow(-a*pow(4,-1,modulus),j,modulus) % modulus


def main():
    count = 0
    for p in (3,5,7,11,13,17,19):
        for h in (1,2,3):
            for j in (*range(60),p**3-1,p**3):
                assert log_unit(j,p,h) == classical_log_unit(j,p,h)
                count += 1
    print("Exact normalized j=1728 log jets against full binomial:",count)
    print("Binary degree with j=10^100+7, p=3, h=4:",log_unit(10**100+7,3,4))


if __name__ == "__main__":
    main()
