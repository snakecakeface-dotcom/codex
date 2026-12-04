import textwrap
import os

root = r"c:\code\codex\content\topics"
files = [
    "data-center-waste-heat-characterization.md",
    "data-center-district-heating.md",
    "data-center-cooling-design.md",
    "data-center-agricultural-heat-use.md",
]


def count_wrapped(path, width=96):
    lines = open(path, encoding="utf-8").read().splitlines()
    end = lines.index("---", 1)
    out = []
    in_math = False
    for i, line in enumerate(lines):
        if i <= end:
            out.append(line)
            continue
        st = line.strip()
        if st == "$$":
            in_math = not in_math
            out.append(line)
            continue
        if (
            in_math
            or st.startswith("|")
            or st.startswith("#")
            or st.startswith("- ")
            or st.startswith("$$")
        ):
            out.append(line)
            continue
        if len(line) <= width:
            out.append(line)
            continue
        out.extend(
            textwrap.wrap(
                line, width=width, break_long_words=False, break_on_hyphens=False
            )
        )
    return len(lines), len(out)


def rewrite(path, width):
    lines = open(path, encoding="utf-8").read().splitlines()
    end = lines.index("---", 1)
    out = []
    in_math = False
    for i, line in enumerate(lines):
        if i <= end:
            out.append(line)
            continue
        st = line.strip()
        if st == "$$":
            in_math = not in_math
            out.append(line)
            continue
        if (
            in_math
            or st.startswith("|")
            or st.startswith("#")
            or st.startswith("- ")
            or st.startswith("$$")
            or st.startswith("\\[")
            or st.startswith("\\]")
        ):
            out.append(line)
            continue
        if len(line) <= width:
            out.append(line)
            continue
        out.extend(
            textwrap.wrap(
                line, width=width, break_long_words=False, break_on_hyphens=False
            )
        )
    text = "\n".join(out) + "\n"
    open(path, "w", encoding="utf-8", newline="\n").write(text)
    return len(out)


targets = {
    "data-center-waste-heat-characterization.md": 100,
    "data-center-district-heating.md": 100,
}
for fn, width in targets.items():
    n = rewrite(os.path.join(root, fn), width)
    print(n, fn)
