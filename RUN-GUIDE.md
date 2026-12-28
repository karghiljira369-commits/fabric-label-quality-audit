# Run and submit Task 3

The notebook is built to run using the original Torodo kit. On Google Colab, upload the original task ZIP in Files and open the notebook, then choose Runtime > Run all. On Windows, from this folder:

```powershell
python -m pip install -r requirements.txt
python .\run_task3.py --data "<path-to-extracted-task-3-kit>"
```

The runner saves the notebook with all outputs and creates CSV tables, contact sheets, and the memo.

The optional independent human review is pending. Give another person the revised guide and blind patch sheet without the answers, enter their 20 ratings in reviewer_template.csv, and run score_reviewer.py. Do not claim that this review happened until actual responses have been collected.
