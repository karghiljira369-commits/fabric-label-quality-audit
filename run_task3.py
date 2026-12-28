import argparse
import base64
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import traceback

parser = argparse.ArgumentParser(description="Execute Task 3 notebook and keep its outputs.")
parser.add_argument("--data", required=True, type=Path, help="Folder containing annotations.csv and images")
args = parser.parse_args()
data = args.data.resolve()
here = Path(__file__).resolve().parent
file = here / "label_quality_audit_task3.ipynb"
nb = json.loads(file.read_text(encoding="utf-8"))
os.chdir(here)
os.environ["MPLBACKEND"] = "Agg"
import matplotlib.pyplot as plt

state = {"DATA_ROOT": data, "__name__": "__main__"}
active_output = []
def show(*args, **kwargs):
    for number in plt.get_fignums():
        fig = plt.figure(number)
        buffer = io.BytesIO()
        fig.savefig(buffer, format="png", dpi=72, bbox_inches="tight")
        active_output.append({
            "output_type": "display_data",
            "data": {"image/png": base64.b64encode(buffer.getvalue()).decode("ascii"),
                     "text/plain": ["<Figure>"]},
            "metadata": {},
        })
    plt.close("all")
plt.show = show

execution_count = 0
for index, cell in enumerate(nb["cells"]):
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    compile(source, f"cell {index}", "exec")
    cell["execution_count"] = None
    cell["outputs"] = []

# Execute each code cell in order.
for index, cell in enumerate(nb["cells"]):
    if cell["cell_type"] != "code":
        continue
    source = "".join(cell["source"])
    execution_count += 1
    cell["execution_count"] = execution_count
    buffer = io.StringIO()
    active_output = []
    try:
        with contextlib.redirect_stdout(buffer):
            exec(compile(source, f"cell {index}", "exec"), state)
    except Exception as exc:
        cell["outputs"] = [{"output_type": "error", "ename": type(exc).__name__, "evalue": str(exc), "traceback": traceback.format_exc().splitlines()}]
        nb_path = here / "label_quality_failed.ipynb"
        nb_path.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"FAILED cell {index}: {exc}", file=sys.stderr)
        raise
    if buffer.getvalue():
        active_output.insert(0, {"output_type": "stream", "name": "stdout", "text": buffer.getvalue().splitlines(True)})
    cell["outputs"] = active_output
    print(f"Cell {execution_count}: PASS")
    print(buffer.getvalue(), end="")
file.write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
print("Notebook saved:", file)
print("Full notebook executed successfully.")

