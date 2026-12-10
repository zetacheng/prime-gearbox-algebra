# Adaptive contraction precision

Given uniform local coefficient access, first contract at h=1 and on a finite truncated zero retry with h doubled. For a nonzero scalar of finite depth κ, the procedure stops at h≤2(κ+1). Agreement of different precisions is guaranteed by the reduction maps between the normalized semirings. Empty support terminates immediately. Exact zero in a nonempty network needs an extra proof, a magnitude certificate, or a precision cap with a lower-bound result.

The two terms 1 and 2^H−1 force depth H at p=2. Any method receiving only residues through h≤H is unable to distinguish them from 1 and −1. Complexity includes each precision query, any coefficients rebuilt after a retry, and the widths of all contracted tables. For a finite network of exact integer weights with a proved |Z|≤B, the known normalized residue can certify zero once its inferred divisibility exceeds B. This extra argument is unavailable for a generic residue oracle.
