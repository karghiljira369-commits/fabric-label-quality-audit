import pandas as pd
from pathlib import Path

root=Path(__file__).resolve().parent
answers=pd.read_csv(root/'reviewer_template.csv',keep_default_na=False)
truth=pd.read_csv(root/'clean_labels.csv')
if len(answers)!=20 or not answers.image_id.is_unique:
    raise ValueError('Use exactly the 20 unique blind IDs supplied in the template.')
allowed={'ok','hole','stain','broken_end','slub'}
answers.reviewer_label=answers.reviewer_label.str.strip().str.lower()
if not answers.reviewer_label.isin(allowed).all():
    raise ValueError('Independent reviewer must supply one valid label for every image.')
evaluation=answers.merge(truth,on='image_id',how='left',validate='one_to_one')
if evaluation.final_label.isna().any():
    raise ValueError('Unknown or excluded image ID.')
evaluation['agrees']=evaluation.reviewer_label==evaluation.final_label
evaluation.to_csv(root/'independent_reviewer_results.csv',index=False)
correct=int(evaluation.agrees.sum())
print(f'Independent review agreement: {correct}/20 = {correct/20:.1%}')
(root/'independent_review.md').write_text(
    f'# Independent reviewer agreement\n\n{correct} of 20 reviewer labels agreed with the proposed final labels ({correct/20:.1%}). '
    'This exercise measures agreement with the cleaned labels, not independent truth or factory performance. '
    'Review disagreements before adopting the guide.\n',encoding='utf-8')
