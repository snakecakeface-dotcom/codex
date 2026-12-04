import textwrap
p=r"c:\code\codex\_topic_bodies\calling-engineering-harness.body.md"
lines=open(p,encoding="utf-8").read().splitlines()
n=0
out=[]
for ln in lines:
    if len(ln)>100 and not ln.startswith("|") and not ln.startswith("#"):
        w=textwrap.wrap(ln, width=96)
        out.extend(w)
        n += len(w)
    else:
        out.append(ln)
print("wrapped_lines", len(out), "from_long", n, "nlines", len(lines))
