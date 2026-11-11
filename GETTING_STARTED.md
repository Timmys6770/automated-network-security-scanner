# Getting Started – IT 359 Group Repository

Welcome! This private repository belongs to **your group only**. Your group members and the
instructor/TAs can see it; other groups cannot.

---

## 1. Accept your invitation
1. Check the email linked to your GitHub account for an invite to this repository
   (or go to <https://github.com/notifications>).
2. Click **Accept invitation**. Invitations expire after 7 days – ask the instructor to resend if needed.

## 2. Pick one way to upload work

### Option A – Web browser (easiest)
1. Open the folder you want (`code/`, `slides/`, or `docs/`).
2. Click **Add file → Upload files** and drag your files in.
3. Write a short message describing the change (e.g., `Add week 5 port scanner`).
4. Choose **Create a new branch … and start a pull request** → **Propose changes** → **Create pull request**.
5. A groupmate (or the instructor) reviews and clicks **Merge**.

> The browser only accepts files up to 25 MB – the same as the class limit.

### Option B – GitHub Desktop (best for frequent uploads)
1. Install from <https://desktop.github.com> and sign in.
2. **File → Clone repository** → pick this repo → choose a folder **outside Dropbox/OneDrive**.
3. **Before you start working:** click **Fetch origin → Pull**.
4. Add or edit files in the cloned folder.
5. In GitHub Desktop, write a summary → **Commit** → **Push origin**.

### Option C – Command line
```bash
git clone https://github.com/<org>/<this-repo>.git
cd <this-repo>
git pull                      # always pull first
git add .
git commit -m "Add week 5 port scanner"
git push
```

## 3. Working as a group without conflicts
- **Pull before you start, push when you finish.** Most problems come from skipping this.
- Don't edit the same file at the same time. Split work by file (e.g., `scanner.py` vs. `report.py`).
- For slides, have **one person** own the final `.pptx`; others send their slides to that person
  or upload separate files (e.g., `slides/week05_part2_lee.pptx`).
- If GitHub reports a conflict you don't understand, stop and ask the instructor – don't delete the repo.

## 4. File size limit (25 MB)
An automatic check runs on every upload. If it fails (red ❌ on your pull request), a file is too big. Fix it by:
- **PowerPoint:** File → Compress Pictures → *Email (96 ppi)*, and remove embedded videos (link to them instead).
- Exporting the deck to **PDF**.
- Splitting very large files into parts.

These file types are blocked automatically: videos, VM/disk images, `.zip`/`.7z`/`.rar` archives, and secret
files like `.env` or private keys. See [.gitignore](.gitignore) for the full list.

## 5. Never commit
- Passwords, API keys, tokens, SSH keys
- Personal data about other people
- Virtual machine images or large datasets

If you accidentally commit a secret, **tell the instructor immediately** and change that password/key.
Deleting the file is not enough – it stays in the history.

## 6. Checklist before each deadline
- [ ] Main [README.md](README.md) is filled in (members, summary, how to run, who did what)
- [ ] Code is in `code/`, slides in `slides/`, reports in `docs/`
- [ ] Files follow the naming rule `weekXX_topic.ext`
- [ ] All pull requests are merged into `main`
- [ ] File size check shows a green ✔
