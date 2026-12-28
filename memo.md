# Memo to the quality head

The training annotations are unreliable in two different ways. Out of 449 images with comparable judgements, 141 (31.4%) disagree. A's paper-entered labels in batches 7 and 8 agree with C only 24.0% and 12.2% before alignment, but 91.8% and 87.8% after a one-row shift. This supports a transcription problem, not a sudden loss of inspector skill. C and B also disagree disproportionately on stain versus normal cloth; faint stains and defect orientation require consistent rules.

We removed 3 near-black frames and 6 exact pixel matches to the gold set. The same logistic regression model scored macro-F1 0.868 using the original house-rule labels, 0.925 using unanimous labels only, and 0.920 using cleaned labels. Cleaning improved the score by 0.052 macro-F1 points. The unanimous-only model scored 0.925 versus 0.920 for the cleaned model. The cleaned model retained 141 more training patches and raised stain recall from 0.632 to 0.684. Residual label uncertainty and a small gold set limit conclusions about the difference. The data is synthetic, and this result does not validate a factory deployment.

Recommended changes:
1. Enter judgements directly on a tablet displaying the image ID; if paper is unavoidable, verify every row and batch boundary before import.
2. Use the revised visual guide and a consistent zoom; any visible localized soft-edged stain is a stain, not merely a lighting gradient.
3. Add two-reviewer adjudication for disagreements, automatic unreadable-frame and duplicate checks, and a regular blind 20-patch agreement exercise.

The independent 20-patch human review is prepared but pending; do not treat the proposed visual decisions as independently confirmed.
