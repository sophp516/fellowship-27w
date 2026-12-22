# Fellowship 27W: Git Practice

Add yourself to our coffee chat matcher, then find out who you're paired with.
Along the way you'll use branches, commits, pull requests, merges, `.env` files,
and `.gitignore`.

You need Git, Python 3, and a GitHub account with access to this repo. There are
no packages to install. On Windows, use `python` if `python3` doesn't work.

## Part 1: Set up

```bash
git clone https://github.com/sophp516/fellowship-27w.git
cd fellowship-27w
python3 coffee_chat.py
```

It fails because you don't have a `.env` file yet. Create one from the template:

```bash
cp .env.example .env
```

Open `.env` and fill in `MY_NAME` and `TEAM_SECRET`. Your instructor will give you
the secret.

**Why not put the secret in the code?** Anyone who can see the repo can see
everything committed to it, including its full history. Secrets stay in `.env` on
your computer, and `.env.example` shows others which values they need.

Now check that Git is ignoring your `.env`:

```bash
git status
```

`.env` should **not** be listed. Look in `.gitignore` to see why.

## Part 2: Add yourself on a branch

```bash
git switch -c add-your-name
```

In `coffee_chat.py`, add a line for yourself at the end of `FELLOWS`. Your fun fact
should finish the sentence "You're getting coffee with Ada, who ...":

```python
    {"name": "Your Name", "fun_fact": "once ate 12 tacos in one sitting"},
```

Run `python3 coffee_chat.py` to check that it works, then look at your change and
commit it:

```bash
git diff
git add coffee_chat.py
git commit -m "Add Your Name to fellows"
git push -u origin add-your-name
```

## Part 3: Open a pull request

1. Open the repo on GitHub and click **Compare & pull request**.
2. Write a short title and description, then create the pull request.
3. Ask a classmate to review it. Review someone else's while you wait.
4. Once it's approved, click **Merge pull request**.

## Part 4: Fix a merge conflict

If someone merged before you, GitHub may say your branch has conflicts. That's
expected: you both edited the same spot. Bring the latest `main` into your branch:

```bash
git switch add-your-name
git pull --no-rebase origin main
```

Open `coffee_chat.py` and you'll see something like this:

```
<<<<<<< HEAD
    {"name": "You", "fun_fact": "..."},
=======
    {"name": "Classmate", "fun_fact": "..."},
>>>>>>> 0b3b8cc...
```

Keep **both** lines and delete the three marker lines. Run the script to check it,
then finish the merge:

```bash
git add coffee_chat.py
git commit -m "Merge main into add-your-name"
git push
```

Your pull request updates automatically.

## Part 5: Meet your match

Once everyone has merged:

```bash
git switch main
git pull
python3 coffee_chat.py
```

Find your partner and check that they got you too. If they didn't, one of you has
an old `main` or a different `TEAM_SECRET`.

## Discuss

- What would happen if you committed `.env` by accident? Would deleting it in a new
  commit fix the problem?
- Why do we commit `.env.example` but not `.env`?
- Why work on a branch instead of committing straight to `main`?
