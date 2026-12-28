# Agreement and label-quality audit

Comparable patches: 449; unanimous: 308 (68.60%); disagreement: 141 (31.40%). One image, patch_0400, originally has only one supplied label and is not counted as agreement or disagreement.

## Pairwise Cohen's kappa and raw agreement
| pair | batch | n | agreement | kappa |
|---|---|---|---|---|
| A–B | all | 300 | 0.850 | 0.798 |
| A–B | 1 | 50 | 0.800 | 0.728 |
| A–B | 2 | 50 | 0.920 | 0.888 |
| A–B | 3 | 50 | 0.900 | 0.850 |
| A–B | 4 | 50 | 0.820 | 0.767 |
| A–B | 5 | 50 | 0.820 | 0.754 |
| A–B | 6 | 50 | 0.840 | 0.794 |
| A–C | all | 299 | 0.649 | 0.538 |
| A–C | 4 | 50 | 0.840 | 0.788 |
| A–C | 5 | 50 | 0.860 | 0.804 |
| A–C | 6 | 50 | 0.920 | 0.895 |
| A–C | 7 | 50 | 0.240 | -0.032 |
| A–C | 8 | 49 | 0.122 | -0.118 |
| A–C | 9 | 50 | 0.900 | 0.870 |
| B–C | all | 150 | 0.807 | 0.744 |
| B–C | 4 | 50 | 0.840 | 0.791 |
| B–C | 5 | 50 | 0.740 | 0.628 |
| B–C | 6 | 50 | 0.840 | 0.792 |

## Confusion tables (row inspector vs column inspector)

### A–B
| label | ok | hole | stain | broken_end | slub |
|---|---|---|---|---|---|
| ok | 108 | 5 | 5 | 2 | 3 |
| hole | 2 | 38 | 4 | 1 | 0 |
| stain | 7 | 2 | 51 | 0 | 1 |
| broken_end | 1 | 1 | 0 | 30 | 2 |
| slub | 2 | 2 | 2 | 3 | 28 |

### A–C
| label | ok | hole | stain | broken_end | slub |
|---|---|---|---|---|---|
| ok | 83 | 2 | 11 | 4 | 7 |
| hole | 6 | 29 | 4 | 4 | 3 |
| stain | 19 | 4 | 28 | 4 | 4 |
| broken_end | 7 | 3 | 4 | 27 | 2 |
| slub | 3 | 5 | 3 | 6 | 27 |

### B–C
| label | ok | hole | stain | broken_end | slub |
|---|---|---|---|---|---|
| ok | 51 | 0 | 0 | 1 | 1 |
| hole | 4 | 20 | 2 | 1 | 2 |
| stain | 8 | 0 | 16 | 0 | 2 |
| broken_end | 1 | 1 | 0 | 19 | 1 |
| slub | 2 | 0 | 1 | 2 | 15 |

## Process error: paper-entry row shift
| batch | before_n | before_agreement | after_n | after_agreement |
|---|---|---|---|---|
| 7 | 50 | 0.240 | 49 | 0.918 |
| 8 | 49 | 0.122 | 49 | 0.878 |
The near-zero offset-0 agreement in batches 7–8 and high agreement at a one-row offset isolate the likely data-entry problem to A's paper-entered block. A and C use normal alignment in the other common batches. The corrected rule moves A's labels down one row within each affected batch. The first image relies on C, and the final unmatched paper entry is discarded, rather than borrowing a label from another batch.

## Visual confusion: stain versus normal
Inspector C labelled 8 B-labelled stain patches as ok, whereas the reverse occurred 0 times across overlapping batches. This is evidence of systematic disagreement, not proof that B is always right. Review the soft-edged examples (patch_0174 and patch_0027). A localized faint stain counts; smooth lighting does not. Vertical dark gaps and horizontal bright slubs also need orientation checks (patch_0006, patch_0128).

## Hygiene
9 training images removed before modelling: 3 near-black frames and 6 exact decoded-pixel overlaps with the gold set. See label_audit.csv for IDs and reasons. No gold labels were consulted until evaluation.

## Inspector comparison
House-rule agreement is a biased proxy, not independent accuracy.
| inspector | labelled | house_rule_agreement |
|---|---|---|
| A | 449 | 0.984 |
| B | 300 | 0.873 |
| C | 300 | 0.673 |
At final evaluation, the six train/gold pixel overlaps allowed a limited direct comparison of original labels with gold truth. These images were excluded from all training.
| inspector | matching_gold_patches_labelled | correct | accuracy |
|---|---|---|---|
| A | 6 | 6 | 1.000 |
| B | 5 | 4 | 0.800 |
| C | 3 | 3 | 1.000 |
The tiny overlap counts are not representative of inspector accuracy across 450 training patches.
