import textwrap
p=r"c:\code\codex\_topic_bodies\calling-engineering-harness.body.md"
text=open(p,encoding="utf-8").read()
lines=text.splitlines()
out=[]
for ln in lines:
    if len(ln)>100 and not ln.startswith("|") and not ln.startswith("#") and not ln.startswith("$$") and not ln.startswith(r"\["):
        out.extend(textwrap.wrap(ln, width=100, break_long_words=False, break_on_hyphens=False))
    else:
        out.append(ln)
print("wrapped", len(out), "words", len(text.split()), "chars", len(text))
