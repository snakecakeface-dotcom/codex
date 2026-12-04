---
id: git-basics
title: Git basics
domain: Coding
status: outline
blurb: Track deliberate, reviewable changes to code and knowledge with Git.
tags:
- git
methodologies:
- computational-workflow
requires: []
citations:
- cite.topic-git-progit
equations:
- eq.automotive.requirement_coverage
- eq.systems.requirement_trace
- eq.coding.git_churn
- eq.coding.unit_test_pass_rate
- eq.coding.git_diff_stat
- eq.systems.defect_density
---

# Git basics

Git records project history as commits: snapshots of tracked files with metadata and a link to earlier history. It lets a team inspect how code and knowledge changed, compare work, and combine independent lines of development. A repository contains the working tree, an index (the staging area), and committed history. Understanding these separate places is essential before using commands that rewrite or remove work.

## The edit-to-commit cycle

After editing files, inspect the working tree with `git status` and review differences with `git diff`. Stage only the changes intended for the next snapshot; staging lets a commit contain a coherent subset of the current edits. Review staged changes with `git diff --cached`, then commit with a concise message that explains the intent. A commit records the staged snapshot, not every uncommitted change in the folder. `git log` helps inspect committed history.

## Checkable example

Suppose a topic article and an unrelated test file are both modified. Status reveals both paths. Stage only the topic article, inspect the staged diff, and commit it with a message describing the article update. The test edit remains in the working tree for a later change. This staged-versus-unstaged distinction is a practical safeguard against mixing unrelated work. Before any destructive operation, inspect status and diff, and understand whether it affects the index, working tree, or history.

## Branches and collaboration

A branch is a movable name for a line of commits. Create a branch for an isolated change, commit small reviewable steps, then merge or rebase according to the project’s policy. A remote is a named connection to another repository; fetching updates knowledge of remote history, while pushing publishes commits. Shared history should not be rewritten casually because collaborators may already depend on it.

Git is not a substitute for tests or backups, and a commit does not guarantee correctness. Pro Git’s “Git Basics” chapters explain repositories, staging, commits, and remotes. For numerical work, pair version control with [testing numerical code](topic.html?id=testing-numerical-code).

When resolving conflicts, compare both versions against the intended behavior rather than selecting one side automatically. After the merge, inspect the complete result and run the relevant checks before committing. Commits are most useful when they are small enough to review but large enough to represent a coherent change; history then becomes an audit trail that supports maintenance and reproducibility.

For shared projects, pull or fetch before integrating changes and resolve divergent histories deliberately. Keep generated files and local data under version control only when the project policy calls for them; large or sensitive artifacts often need separate handling. A clean working tree before switching branches reduces accidental carryover and makes later comparisons easier to interpret.
