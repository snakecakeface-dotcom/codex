# Git basics

Git records project history as commits: snapshots of tracked files, with metadata and a parent link. A team can see what changed, compare two lines of work, and combine them on purpose. This article answers where a change actually sits (working tree, index, or commit), how to stage a coherent snapshot, how branches and remotes behave, how to read a line diff, and which attached scores are neighbors of Git rather than Git commands. A repository is not a test suite and not a backup plan. It is the audit trail those other practices can point at.

## Three places a change can be

A repository holds three places that beginners collapse into “the folder”:

| Place | What it contains | Typical inspection |
|---|---|---|
| Working tree | Files as they are on disk now, including edits not yet staged | `git status`, `git diff` |
| Index (staging area) | The snapshot proposed for the next commit | `git diff --cached` |
| Commit (HEAD and its parents) | A stored snapshot plus author, message, and parent id | `git log`, `git show` |

Editing a file changes only the working tree. `git add` copies the selected content into the index. `git commit` writes a commit from the index, not from every dirty file in the folder. That split is the whole safety property of a small commit: unrelated edits can sit unstaged while one topic lands in history.

`git status` is the map. It names untracked files, unstaged modifications, and staged modifications separately. Read it before any command that discards work. `git diff` is the unstaged delta. `git diff --cached` is the staged delta. If those two views disagree, the next commit will not match what the editor currently shows.

## The edit-to-commit cycle

The cycle for a deliberate change:

1. Edit. Keep the change about one intent: a topic paragraph, a test, or a bugfix, not all three unless they are one reviewable story.
2. `git status` and `git diff`. Confirm the paths and that secrets, local data, and generated catalogs are absent.
3. Stage a subset. `git add` on the paths that belong in this snapshot. A path left unstaged stays in the working tree.
4. `git diff --cached` again. This is the review of what will be stored.
5. Commit with a message that states the intent. The message is for a reader of `git log` six months later, including you.
6. `git status` once more. The remaining dirty files are the next unit of work, not a surprise.

**Checkable example.** Two files are modified and nothing is staged yet. `content/topics/git-basics.md` has 12 inserted lines and 0 deleted lines. `tests/test_units.py` has 4 inserted lines. `git status` lists both. Stage only the topic file. `git diff --cached --stat` then reports the topic path with 12 insertions; the test path is absent from that stat. `git diff --stat` still reports the test path with 4 insertions. Commit the staged snapshot. `git status` afterwards lists only `tests/test_units.py` as modified. The commit’s net line delta uses the staged counts:

$$
\Delta=\mathrm{ins}-\mathrm{del}
$$

[eq.coding.git_diff_stat] is a line-oriented diff. Here \(\mathrm{ins}=12\), \(\mathrm{del}=0\), so \(\Delta=12\). The 4 test lines are not in \(\Delta\) for that commit. They remain available for a later snapshot. This is the staged-versus-unstaged distinction: a commit records the index, and the working tree can still be dirty.

A line-oriented diff counts lines the tool counts. A reflow that wraps one paragraph can look like a large \(\Delta\) with no behavior change. Agree on the counter (the same Git diff options) before comparing churn across weeks. That is the assumption on the next rate as well.

## Churn, and what it does not mean

Over an interval \(\Delta t\), line churn is

$$
\chi=\frac{LoC_{\mathrm{added}}+LoC_{\mathrm{deleted}}}{\Delta t}
$$

[eq.coding.git_churn]. The assumption is a consistent line-counting tool. Added and deleted lines both count: a rewrite that inserts 200 and deletes 200 is churn 400 over that interval, while the net delta [eq.coding.git_diff_stat] is 0. Net delta answers “did the file grow?”. Churn answers “how much text moved?”.

Worked interval. In seven days the branch adds 200 lines and deletes 50. \(\Delta t = 7\) days, so \(\chi = 250/7 \approx 35.7\) lines per day. The same week’s net delta is \(200-50=150\). Neither number says the code got better. Pair the history with a defined test suite:

$$
P=\frac{N_{\mathrm{pass}}}{N_{\mathrm{tests}}}
$$

[eq.coding.unit_test_pass_rate]. If 19 of 20 tests pass, \(P=0.95\). A commit that raises churn and drops \(P\) is a regression with a paper trail. A commit that raises churn and leaves \(P=1\) on a *defined* suite still says nothing about cases the suite omits. The pass-rate assumption is that the suite is defined. “The tests we remembered” is not a denominator.

## Branches

A branch is a movable name for a commit. `HEAD` is the commit you have checked out; the branch name points at that commit and advances when you commit. Creating a branch does not copy the files. It adds a second name at the current commit so the next commits can diverge.

Use a branch for one reviewable change. Small commits on that branch are easier to read than one commit that mixes a topic rewrite, a solver tweak, and a plot style. The project’s policy chooses merge or rebase when the branch comes back. Both can produce a correct tree. They differ in history shape. Merge keeps a merge commit with two parents when the histories diverged. Rebase replays your commits on top of the other tip, which rewrites those commit ids.

Shared history that other people have already fetched should stay put. Rewriting it forces every collaborator to reconcile old ids. Local commits that have not been pushed are the ones a rebase can still tidy.

Switching branches with a dirty working tree carries uncommitted edits along when they do not conflict, and refuses when they would overwrite. A clean status before switching makes the later diff mean what you think it means.

## Merges, conflicts, and remotes

A remote is a named connection to another repository. `git fetch` updates your knowledge of that remote’s branches and does not change your working files. `git push` publishes commits you already have. Pulling is fetch plus an integration step; know which integration (merge or rebase) the project configured before you use it as a habit.

When two commits edit the same lines, integration stops in conflict. The file then contains both sides. Compare each side with the behavior you intend, then write the resolved text. A mechanical “take ours” selection is how a tested fix disappears. After the file is resolved, stage it and run the tests that cover the touched behavior before the merge commit. The pass rate above is the score for that run, on the suite you actually executed.

| Situation | Command idea | Working tree after success |
|---|---|---|
| Update remote-tracking names only | `git fetch` | Unchanged |
| Publish local commits | `git push` | Unchanged; remote gains the commits |
| Integrate a diverged branch | `git merge` or `git rebase` per policy | Combined content, or conflict markers if overlapping |
| Inspect one stored snapshot | `git show` on a commit id | Unchanged; output is the record |

Fetch before you integrate, so the conflict you resolve is against current remote work rather than against last week’s memory of it.

## Neighbors: requirements and defect scores

Git history is often where a team stores the requirements list and the verification record. Two attached scores count those artifacts. They are not Git objects.

Requirements coverage on a frozen set is

$$
c=\frac{N_{\mathrm{verified}}}{N_{\mathrm{requirements}}}
$$

[eq.automotive.requirement_coverage]. The assumption is that the requirements set is frozen for the metric. Worked set: 40 requirements, 30 with a recorded verification, \(c=0.75\). This ratio is a neighbor of the commit graph: it scores a frozen requirements list, and Git only stores the files you committed. A commit message that says “verified” does not increment \(N_{\mathrm{verified}}\) until the verification record itself says so.

Trace coverage on a consistent baseline is

$$
C_{\mathrm{trace}}=\frac{N_{\mathrm{traced}}}{N_{\mathrm{req}}}
$$

[eq.systems.requirement_trace]. With 40 requirements and 36 that link to a source and a downstream test or design element, \(C_{\mathrm{trace}}=0.9\). Trace coverage can be 0.9 while verified coverage is 0.75: a link is not a passed test. Version the matrix in Git so the baseline that produced 0.9 is recoverable. The formula still does not read `git log` for you.

Defect density is

$$
\rho_d=\frac{N_{\mathrm{defects}}}{\mathrm{KSLOC}}
$$

[eq.systems.defect_density], with a consistent source-lines count. Eight defects against 4 KSLOC give \(\rho_d=2\) per thousand lines. This density is a neighbor of churn and of \(\Delta\): those count lines moved in a diff, while \(\rho_d\) counts defects per size of the tree. A high-churn week can add lines, delete lines, and add no defects, and the density will move only because the denominator moved. Publish the SLOC rule with the number.

## What belongs in the history

Version source, tests, topic articles, and the small configuration needed to rebuild. Generated catalogs, local environment paths, and bulky binary outputs usually stay out unless the project policy names them. A generated `catalog.js` that is rebuilt by a tool will produce noisy diffs and false churn. Secrets in a committed config file stay in history after a later delete; the fix is history-aware and is a project decision, not a quiet `git add`.

Large or sensitive artifacts need a separate store. Git will accept a big file and then every clone will pay for it. Decide before the first push.

Commit size is a review constraint. A commit small enough to read and large enough to build or to explain one intent is the useful grain. `git log` then works as an audit trail for a numerical change: which commit introduced a tolerance, which commit recorded the mesh study, which commit left the test file unstaged on purpose.

## How the workflow fails

| Failure | What you see | What it costs |
|---|---|---|
| Commit from a dirty tree without looking | Unrelated test and topic edits in one snapshot | Reviewers cannot revert one intent |
| Reading `git diff` and staging with `git add -A` anyway | Staged stat includes files you meant to hold | The next commit’s \(\Delta\) mixes purposes |
| Rewriting pushed history | Collaborators have commit ids you removed | Extra recovery, lost review comments on old ids |
| Resolving a conflict by deleting one side | The file compiles; a test that lived only on that side is gone | Pass rate drops, or worse, the suite no longer covers the case |
| Counting churn across a reflow | \(\chi\) spikes, behavior unchanged | A process metric that punishes formatting |
| Treating \(c\) or \(\rho_d\) as Git output | A dashboard number with no frozen baseline or SLOC rule | The assumption of the formula is already false |
| Committing generated catalogs and data dumps | Diffs dominated by noise | Real edits are hard to find in `git show` |

Before any operation that drops uncommitted work, name which of the three places it touches. A command that resets the index leaves the working tree. A command that resets the working tree to the last commit drops unstaged edits. A command that moves a branch pointer rewrites what “current history” means. Inspect status and diff first, and keep a copy of work you cannot regenerate.

## Limits and links

Git does not compile, does not check units, and does not decide that a requirements baseline is the right baseline. Pro Git’s “Git Basics” chapters are the narrative reference for repositories, staging, commits, and remotes; this article is the project-facing slice plus the scores that show up beside a Codex history.

Use history together with [Testing numerical code](topic.html?id=testing-numerical-code) so a commit’s \(P\) is measured on a defined suite. Requirement ratios connect to [Requirements and interfaces](topic.html?id=requirements-interfaces) and [Verification and validation](topic.html?id=verification-validation). The files you diff are often the topics linked from [Python basics](topic.html?id=python-basics) and [Functions and modules](topic.html?id=python-functions-modules).
