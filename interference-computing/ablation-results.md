# Ablating individual transformations

The table counts coefficient multiplications in the transition phase. Final decode cost is separate, since it depends on the number of live monomials and nonzero group-ring columns. Every ablation produced the exact same output vector.

| Fixture | Full | Without signed grouping | Without support elimination | Uniform retained precision |
| --- | ---: | ---: | ---: | ---: |
| Paired | 82 | 218 | 156 | 92 |
| Large shifts | 249 | 249 | 10920 | 307 |
| Small dense | 1465 | 1465 | 3325 | 1715 |
| Long repetitions | 3440 | 3440 | 414720 | 5216 |

On large shifts the full pass decoded 6 columns versus 159 without support, with 5 versus 423 retained monomials. On long repetition there were 15 peak live states versus 6438 without support. These gains are exact comparisons with ablated polynomial DP on the same compact inputs. The [cyclic baseline](benchmark-results.md) is faster in the large repetition case. Even when fewer multiplications result, computing a charge and maintaining the additional state can offset a measured timing saving.
