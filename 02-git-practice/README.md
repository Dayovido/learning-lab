# 02 · Git

**Goal:** use Git confidently for my own work and for collaborating on co-authored code.

Do these in a terminal, inside your local copy of `learning-lab` (see the START_HERE guide for cloning). Log what you did in `git_log_notes.md`.

## Level 1 — the daily loop

1. `git status`, `git log --oneline` — read them before and after every step below.
2. Edit `git_log_notes.md`, then `git add git_log_notes.md` and `git commit -m "Start Git notes"`.
3. `git push` and confirm the change is on GitHub.
4. Edit a file **on the GitHub website**, then bring it down with `git pull`.
5. Use `git diff` to see an unstaged change; undo it with `git restore <file>`.

## Level 2 — branches and pull requests

6. `git switch -c add-ndvi-notes` → commit something → `git push -u origin add-ndvi-notes`.
7. On GitHub, open a **pull request** from that branch, write a description, and merge it.
8. Back locally: `git switch main`, `git pull`, delete the branch (`git branch -d add-ndvi-notes`).

## Level 3 — conflicts (the thing that scares everyone)

9. Run `bash make_conflict.sh`. It creates two branches that edit the same line.
10. `git merge conflict-b` → Git reports a conflict. Open the file, read the `<<<<<<<` / `=======` / `>>>>>>>` markers, keep the right text, then `git add` and `git commit`.
11. Write in your notes what a conflict is in one sentence.

## Level 4 — research hygiene

12. Write a `.gitignore` that keeps out `data/raw/`, `*.tif`, `.env` and `__pycache__/`. Test it with `git status`.
13. Undo the last commit but keep the changes: `git reset --soft HEAD~1`. When is this safe? (Only before pushing.)
14. Tag a version: `git tag -a v0.1.0 -m "First practice release"` and `git push --tags`. Then create a **Release** from the tag on GitHub.
15. Connect a repository to **Zenodo** (START_HERE guide, step 8) so a release gets a DOI. Do it here first, on practice code, before your research repos.

## Golden rules

- Never commit passwords, API tokens or private data. If it happens, rotate (replace) the token immediately; deleting the file is not enough because history keeps it.
- Pull before you start work; push when you stop.
- One logical change per commit.

## Done when

You have merged at least one pull request, resolved a conflict, and made a tagged release.
