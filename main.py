from pathlib import Path

line = "Mix 1 cup flour, ¾ cup milk, 1 egg and 2 tsp baking powder; leave lumps, rest 10 min, cook ¼-cup pancakes in butter over medium, flip when bubbles leave holes and brown side two—don’t iron breakfast."
output = Path("/output")
if output.is_dir():
    (output / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
