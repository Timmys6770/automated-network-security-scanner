# Git and GitHub Tutorial for IT 359

This tutorial walks you through downloading your group's repository, making a
change on a branch, and sharing it with your teammates. You can use it with
Git installed on Windows, macOS, or Linux.

## Git and GitHub: what's the difference?

- **Git** tracks changes to files on your computer. A **commit** is a saved
  snapshot with a message describing the change.
- **GitHub** hosts your group's repository online. A **push** sends your
  commits to GitHub; a **pull** brings changes from GitHub to your computer.
- A **branch** is a separate line of work. A **pull request (PR)** asks your
  group to review and merge that work into `main`.

Your local repository and the copy on GitHub are separate. Saving a file or
making a commit does not automatically upload it.

## 1. Prepare once

1. Accept your invitation to your group's private repository. See
   [GETTING_STARTED.md](GETTING_STARTED.md) if you need help.
2. Install Git from <https://git-scm.com/install/>. Open a terminal: Git Bash
   on Windows, or Terminal on macOS/Linux.
3. Check that Git is installed:

   ```bash
   git --version
   ```

4. Set the name and email recorded on your commits. Replace the examples with
   your own name and the email associated with your GitHub account. If you
   use GitHub's private email address, use that address instead.

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```

5. On GitHub, open **your group's repository**, click **Code**, and copy its
   HTTPS URL. In a terminal, move to a folder where you want to keep your
   work, **outside Dropbox or OneDrive**, then clone it:

   ```bash
   git clone https://github.com/ORGANIZATION/REPOSITORY.git
   cd REPOSITORY
   ```

   Replace the example URL with the one you copied and `REPOSITORY` with the
   folder name created by the clone. You only need to clone once per computer.
   If prompted to authenticate, follow the Git credential manager or browser
   sign-in instructions. GitHub does not accept your account password for Git
   over HTTPS.

## 2. Start a new piece of work

Open a terminal in your cloned repository. Before starting, make sure your
previous work is committed and pushed, then update `main` and create a branch:

```bash
git status
git switch main
git pull --ff-only origin main
git switch -c week05-report
```

Replace `week05-report` with a short, descriptive branch name for your task.
Create a new branch for each task. If `git status` reports uncommitted changes
or a command reports an error, resolve that first; don't proceed blindly. If
`git switch` is unavailable, update Git.

## 3. Edit, check, and commit

1. Add or edit your files using your usual editor. Put source code in `code/`,
   presentations in `slides/`, and reports in `docs/`. Follow the naming rule
   `weekXX_topic.ext`, such as `docs/week05_report.md`.
2. See what changed:

   ```bash
   git status
   git diff
   ```

   `git diff` shows changes to tracked files that haven't been staged yet.
   New files appear in `git status`; open them in your editor to review them.
3. Stage the specific file you want to include, replacing the example path with
   your own. Repeat `git add` for other files you want in this commit.

   ```bash
   git add docs/week05_report.md
   git diff --staged
   git status
   ```

4. Check the staged changes carefully, then save them as a commit:

   ```bash
   git commit -m "Add week 5 report"
   ```

   Use a short message that describes what you changed. A commit is still only
   on your computer until you push it.

## 4. Push and open a pull request

Push your branch to GitHub. Use the same branch name you created above:

```bash
git push -u origin week05-report
```

The `-u` option connects your local branch to the GitHub branch. After this
first push, you can usually use `git push` while on that branch.

1. Open your group's repository on GitHub. Select **Compare & pull request**
   for your branch, or open **Pull requests → New pull request** and select
   your branch as the compare branch and `main` as the base.
2. Give the PR a clear title and explain what you changed. Create the PR.
3. Ask a teammate to review it. Check any feedback and automated checks.
4. Once the review and checks are complete, merge the PR into `main` on
   GitHub. Follow any additional instructions from your instructor.

If you need to make changes after opening the PR, edit the files on the same
branch, run `git add` and `git commit` again, and run `git push`. The PR updates
automatically. When it is merged, return to section 2 for your next task.

## 5. Work safely with your group

- Coordinate who edits each file. Git can often combine separate text changes,
  but PowerPoint, PDF, and other binary files are difficult to merge. Assign
  one person to assemble the final slides or work in separate files.
- If a pull or merge reports a conflict, read the message and ask your
  instructor or a teammate for help. Do not delete the repository or
  force-push to fix it. For text conflicts, choose the correct content with
  your teammate, remove conflict markers, then follow Git's instructions to
  complete the merge.
- Keep each file at or below **25 MB** and follow the file restrictions in
  [GETTING_STARTED.md](GETTING_STARTED.md).
- Never commit passwords, tokens, private keys, or personal data. If a secret
  is committed, tell the instructor immediately and rotate it; deleting the
  file does not remove it from Git history.

## Quick reference

| Command | Purpose |
|---------|---------|
| `git status` | Show the current branch and working-tree status |
| `git switch main` | Move to the `main` branch |
| `git pull --ff-only origin main` | Update local `main` without creating a merge commit |
| `git switch -c branch-name` | Create and switch to a new branch |
| `git diff` | Review unstaged changes to tracked files |
| `git add path/to/file` | Stage a specific file |
| `git diff --staged` | Review changes staged for the next commit |
| `git commit -m "Describe change"` | Save staged changes locally |
| `git push -u origin branch-name` | Publish a new branch |

If a command fails, read its error message and ask for help before trying
commands you don't understand. Include the command and error, but remove any
credentials or sensitive information before sharing them.
