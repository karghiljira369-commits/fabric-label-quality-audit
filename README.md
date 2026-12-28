# Task 3: Label Quality Audit and Clean-Up

A label-quality audit on synthetic 48 × 48 fabric patches for Torodo's fictional Tantuvi Textiles. The task investigates whether inconsistent annotations hurt an image classifier.

## Findings

- 450 training patches; 449 comparable judgements; 308 unanimous (68.60%), 141 disagree (31.40%), one insufficient.
- Shift test exposed a likely one-row paper-transcription error in batches 7–8. Inspector C also disagreed with B on faint stains.
- Removed 9 unusable or leaked training images and reviewed the 60 lowest out-of-fold house-label probabilities.

## Trusted gold-set comparison

| training_labels | training_patches | macro_f1 | recall_ok | recall_hole | recall_stain | recall_broken_end | recall_slub |
|---|---|---|---|---|---|---|---|
| (a) house-rule | 441 | 0.868 | 1.000 | 1.000 | 0.579 | 0.800 | 0.778 |
| (b) unanimous only | 300 | 0.925 | 1.000 | 1.000 | 0.632 | 0.900 | 1.000 |
| (c) cleaned | 441 | 0.920 | 0.977 | 1.000 | 0.684 | 0.900 | 0.944 |

![Gold-set macro-F1](gold_macro_f1.png)

The same scaling and logistic regression settings were used throughout; gold labels were loaded only after the correction decisions. The cleaned set improved macro-F1 by 0.052 compared with the house-rule set. The unanimous-only model scored 0.925 versus 0.920 for the cleaned model. The cleaned model retained 141 more training patches and raised stain recall from 0.632 to 0.684. Residual label uncertainty and a small gold set limit conclusions about the difference.

## Evidence

- Executed notebook and the inspector pivot
- Agreement report, shift test and visual contact sheets
- Label audit and cleaned labels
- Ten disagreement examples and certificate reflection
- Gold evaluation and memo
- Revised labelling guide with clear and difficult examples

A human blind 20-patch review is pending; the review packet and scorer are included. The dataset is synthetic and results are for demonstration, not real factory deployment.

## Reproduction
Use the original Torodo kit (images, annotation CSVs and provided feature module), install requirements, and run the notebook or run_task3.py. Raw training and gold images are not redistributed; the required contact sheets are provided.
