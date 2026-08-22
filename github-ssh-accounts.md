# Managing Multiple GitHub Accounts over SSH

Reference cheat sheet for this machine's setup: **personal** (`imshivamgupta`) and
**work** (`shivam-gupta2_clv`) GitHub accounts, both authenticated via SSH keys
instead of shared HTTPS credentials.

## Current setup

| Account  | GitHub user        | SSH key                    | Host alias      |
|----------|---------------------|-----------------------------|------------------|
| Personal | `imshivamgupta`      | `~/.ssh/id_rsa_personal`     | `github.com`     |
| Work     | `shivam-gupta2_clv`  | `~/.ssh/id_ed25519`          | `github-work`    |

`~/.ssh/config`:
```
Host github.com
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_rsa_personal
  IdentitiesOnly yes

Host github-work
  HostName github.com
  User git
  IdentityFile ~/.ssh/id_ed25519
  IdentitiesOnly yes
```

## List keys available on this system

```bash
ls -la ~/.ssh/*.pub                 # all public keys present
ssh-add -l                          # keys currently loaded in ssh-agent
cat ~/.ssh/config                   # configured host aliases
```

## Check which account a key/host authenticates as

```bash
ssh -T git@github.com               # tests default host (personal here)
ssh -T git@github-work               # tests work alias
```
GitHub replies with `Hi <username>!` confirming the authenticated account.

## Switch which account a repo uses

Check the current remote, then repoint it at the desired host alias:
```bash
git remote -v
git remote set-url origin git@github-work:ORG_OR_USER/REPO.git   # work
git remote set-url origin git@github.com:imshivamgupta/REPO.git  # personal
```

Per-repo local identity (commit author, independent of push auth):
```bash
git config user.name "Your Name"
git config user.email "you@example.com"
```

## Create a brand-new SSH key for another account

```bash
ssh-keygen -t ed25519 -C "email@example.com" -f ~/.ssh/id_ed25519_NEWACCOUNT
```
Then add a matching `Host` block in `~/.ssh/config` with a unique alias and
`IdentityFile`, upload the `.pub` file to the target GitHub account under
Settings → SSH and GPG keys, and test with `ssh -T git@<alias>`.

## Clone a new repo using a specific account

```bash
git clone git@github-work:ORG/REPO.git         # work account
git clone git@github.com:imshivamgupta/REPO.git # personal account
```

## Useful related commands

```bash
ssh-add ~/.ssh/id_ed25519           # load a key into the agent
ssh-add -D                          # clear all loaded keys from agent
gh auth status                      # check gh CLI authenticated account(s)
gh auth switch --hostname github.com --user <username>  # switch gh CLI account
git config --get remote.origin.url  # see which host/account a repo pushes to
```
