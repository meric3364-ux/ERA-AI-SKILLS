# Git and Git LFS reference

Check `git status` and the current branch before mutations. Inspect staged changes before committing. Preview cleanup with `git clean -nd`, and check reachability and remote collaborators before deleting branches or rewriting published history. Use a revert for a published commit when its effect needs to be undone.

| Operation | Commands from the screenshot |
| --- | --- |
| Setup | `git init`, `git clone`, `git config`, `git remote -v`, `git remote add`, `git status`, `git help` |
| Stage and commit | `git add .`, `git add <file>`, `git commit -m`, `git commit -am`, `git diff`, `git diff --staged`, `git restore --staged` |
| Branch | `git branch`, `git branch <name>`, `git switch <branch>`, `git switch -c <branch>`, `git checkout <branch>`, `git branch -d`, `git branch -D` |
| Merge and rebase | `git merge <branch>`, `git merge --abort`, `git rebase <branch>`, `git rebase -i`, `git rebase --continue`, `git rebase --abort`, `git mergetool` |
| Remote | `git fetch`, `git remote prune origin`, `git push --force-with-lease`, `git push -u origin <branch>`, `git push`, `git pull --rebase`, `git pull` |
| Inspect | `git log`, `git log --oneline`, `git log --graph`, `git show`, `git diff HEAD`, `git blame`, `git shortlog` |
| Recover | `git restore <file>`, `git revert <commit>`, `git reset --soft`, `git reset --mixed`, `git reset --hard`, `git reflog`, `git checkout <commit> -- <file>` |
| Stash | `git stash`, `git stash push`, `git stash list`, `git stash show`, `git stash pop`, `git stash apply`, `git stash drop` |
| Commit and tag management | `git commit --amend`, `git cherry-pick`, `git rebase -i HEAD~N`, `git merge --squash`, `git tag`, `git tag -a`, `git describe` |
| Advanced | `git bisect`, `git worktree`, `git submodule`, `git clean -fd`, `git grep`, `git archive`, `git fsck` |
| Data and AI projects | `git lfs install`, `git lfs track`, `git lfs ls-files`, `git lfs pull`, `git lfs push`, `git check-ignore`, `git diff -- . ':(exclude)*.ipynb'` |
| Collaboration and cleanup | `git fetch --all`, `git branch -a`, `git branch --merged`, `git branch --no-merged`, `git push origin --delete <branch>`, `git fetch --prune`, and likely `git gc` (partly obscured). |
