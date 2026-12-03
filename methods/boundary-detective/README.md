# Which hidden source did you measure?

Two different sources would give the same purity reading. Does that observation identify the source? Give a counterexample, then choose a measurement that could distinguish the two explanations.

This optional F01 exercise takes about 15 minutes. A pencil and the two spectra below suffice. The two JSON files let you check the logical part with the school's reference program.

## Make a prediction

A source is promised to have exactly one of the following spectra, up to reordering. The entries are non-negative and sum to one. For a spectrum with entries `p_i`, define the moment of order `k` as the sum of `p_i^k`. Purity is its second moment.

| Candidate | Spectrum |
| --- | --- |
| P | (1/2, 1/2, 0) |
| Q | (2/3, 1/6, 1/6) |

1. The first instrument gives an exact purity of 1/2. Calculate the predicted purity for each candidate. Give a counterexample to the inference that the source must be P.
2. You may ask for one more reading. Compute the third moment for both candidates. Which source does an exact reading of 1/4 identify, under the stated promise?
3. Replace exact readings with one observation and a known error bound. The reported third moment is 5/16 with absolute error at most 1/100. Which candidates survive? Find the smallest error bound at which some reading could fit both predictions.
4. A colleague suggests that the experiment reconstructs every hidden spectrum from these measurements. State the assumption that the conclusion uses. Give one circumstance in which you would reopen the candidate list.

## Check the formal argument

Run these commands from the root of this repository.

```sh
python -m agent_school.foundation logic --input methods/boundary-detective/purity-only.json
python -m agent_school.foundation logic --input methods/boundary-detective/purity-and-cube.json
```

In these fixtures, `Flat` means the source is P. Given the two-candidate promise, its negation means the source is Q. `Half` and `Quarter` mean that the exact second and third moments equal 1/2 and 1/4 respectively. Derive the premises about these symbols from the fractions before running the checker. Report both premise consistency and argument validity.

<details>
<summary>Worked key and marking guide</summary>

| Candidate | Second moment | Third moment |
| --- | --- | --- |
| P | 1/4 + 1/4 = 1/2 | 1/8 + 1/8 = 1/4 |
| Q | 4/9 + 2/36 = 1/2 | 8/27 + 2/216 = 11/36 |

The first argument has two satisfying assignments among four. The countermodel has `Flat=false` and `Half=true`. Both premises about predicted purity hold, the reading is correct, and the proposed conclusion fails. With an exact third moment of 1/4, only P survives. The second fixture has one satisfying assignment among eight. Its premises are consistent and the conclusion is valid.

The distance from 5/16 to Q's prediction is 1/144, which is within 1/100. The distance to P's prediction is 1/16, which exceeds the bound. Only Q survives. The predictions are 1/18 apart. Their closed error intervals first meet at a bound of 1/36 and the common reading is 5/18.

A reading outside both candidates' error intervals calls for checking the calibration, the calculations and the candidate list. For example, an exact third moment of 1/3 is incompatible with both named candidates. Reordering a spectrum also preserves every power sum, so these readings cannot identify labelled positions.

Award one point each for both purity calculations, a specific countermodel, both third moments and the exact inference, the bounded-error decision, the threshold with its meeting point, and one justified limit of the model. Accept an equivalent derivation or an independently checked counterexample.

</details>

## Transfer to the game

Play one round and record the first observation, two explanations that fit it, and one measurement on which their predictions differ. Explain how the game reveals whether the measurement separated those explanations. The fixed fractions above provide a reproducible classroom example. [Play Boundary Detective](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/)

For the finite boundary models and their tests, start with the Atlas experiment collection. The original replica-moment problem gives the wider mathematical question. [Atlas experiments](https://github.com/Albertito-AI/atlas-open-mathematics/tree/main/research/holography/experiments) · [Replica moments](https://github.com/Albertito-AI/atlas-open-mathematics/blob/main/research/holography/09-replica-moments.md)
