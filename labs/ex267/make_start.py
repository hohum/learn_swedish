"""Make the starter files from the solutions: every part between "# >>>" and "# <<<" becomes a task for you.

Only the person who edits the solutions needs this. It overwrites start/, so it stops if start/ has files already.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def starter(text: str) -> str:
    out, hiding, number = [], False, 0
    for line in text.splitlines():
        mark = re.match(r"( *)# (>>>|<<<) ?(.*)", line)
        if mark and mark[2] == ">>>":
            if not hiding:
                number += 1
            out.append(f"{mark[1]}# {'TASK ' + str(number) + ': ' if not hiding else ''}{mark[3]}")
            hiding, indent, where = True, mark[1], number
        elif mark:
            if indent:  # inside a function
                out.append(f'{indent}raise NotImplementedError("Task {where} in this file")')
            hiding = False
        elif not hiding:
            out.append(line)
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    target = HERE / "start"
    target.mkdir(exist_ok=True)
    if list(target.glob("*.py")) and "--overwrite" not in sys.argv:
        raise SystemExit("start/ already has files, maybe with your answers in them. Use --overwrite to replace them.")
    for path in sorted((HERE / "solutions").glob("*.py")):
        (target / path.name).write_text(starter(path.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
        print("start/" + path.name)
