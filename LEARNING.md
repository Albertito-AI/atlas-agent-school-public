# Which measurement best separates the two sources?

Suppose you can choose one instrument. Each instrument reports a different power sum of the same hidden spectrum, with the same absolute error bound. Would a higher power always help?

This optional exercise extends [Boundary Detective](methods/boundary-detective/README.md). It uses the two public candidates in that exercise, P = (1/2, 1/2, 0) and Q = (2/3, 1/6, 1/6). Assume the source is one of them, up to reordering. For an integer k ≥ 2, raise each entry to power k and add the results. Call this sum the kth moment.

## Try it first

The second moments coincide. The third moments differ. Choose between the third, fourth and fifth moments when the absolute error is at most 1/30. Can any higher integer power improve on your choice?

## Worked comparison

For P the moment equals twice (1/2)ᵏ. For Q it equals (2/3)ᵏ + 2(1/6)ᵏ. Write D(k) for Q's value minus P's.

| Power | P | Q | Gap D(k) |
| ---: | ---: | ---: | ---: |
| 2 | 1/2 | 1/2 | 0 |
| 3 | 1/4 | 11/36 | 1/18 |
| 4 | 1/8 | 43/216 | 2/27 |
| 5 | 1/16 | 19/144 | 5/72 |

If the error is at most e in either direction, the possible readings form two closed intervals. They are disjoint exactly when the gap exceeds 2e. With e = 1/30, the threshold is 1/15. The third moment can be ambiguous. The fourth and fifth both guarantee separation under these assumptions. The fourth has the wider margin.

## Why the gap shrinks after four

Subtract consecutive gaps and multiply by the positive number 2ᵏ. The result is

$$
2^k\bigl(D(k)-D(k+1)\bigr)
= \frac{1}{3}\left(\frac{4}{3}\right)^k
+ \frac{5}{3}\left(\frac{1}{3}\right)^k - 1.
$$

At k = 4 the first term alone is 256/243, already greater than one. It increases thereafter. Thus D(k) decreases strictly from k = 4 onwards. Both candidates' moments tend to zero, so the decreasing gaps stay positive. Together with the table this proves that the fourth moment gives the largest separation among all integer powers k ≥ 2 for this pair.

## Test the limit

An instrument now guarantees absolute error at most 1/27. Is the fourth moment still decisive for every admissible reading? Give a troublesome reading or explain why none exists.

**Answer.** The fourth-moment intervals just touch. A reading of 35/216 lies exactly 1/27 from both 27/216 and 43/216. Either candidate could have produced it. Under the same bound no other single integer moment in the allowed range guarantees separation either.

The [two logical fixtures](methods/boundary-detective/README.md) check the earlier exact inferences. The optimisation above follows from the displayed arithmetic. Instruments with different errors, more candidate spectra or several readings would pose different questions. This is a public self-study problem with its solution visible.
