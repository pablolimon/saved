# Saved

A grid of every Instagram post I have saved, updated every week.

## Every week (2 minutes)

1. Export your saved posts to a CSV, the same way as the first time.
2. On GitHub, open the **inbox** folder of this repo.
3. Click **Add file → Upload files**, drop the CSV in, and click **Commit changes**.
4. Wait 2–3 minutes. The website now shows the new saves at the top,
   and the **New this week** button lists them.

You can check progress in the **Actions** tab (green tick = done).

## What happens behind the scenes

- `scripts/merge.py` merges every CSV in `inbox/` into **`data/saved.csv`**, the master spreadsheet.
  New posts go to the top; posts already there get fresh likes and views; nothing is ever deleted,
  so an export that only covers recent saves is fine.
- `scripts/build.py` turns the spreadsheet into the website (`site/index.html`).
- `.github/workflows/update.yml` runs both and publishes to GitHub Pages. It also runs every
  Monday so "New this week" stays current.

## One-time setup

1. **Settings → Pages → Build and deployment → Source: GitHub Actions.**
2. **Settings → Actions → General → Workflow permissions: Read and write permissions.**
3. Open **Actions → Update saved posts → Run workflow** once.
   The site appears at `https://<your-username>.github.io/<repo-name>/`.

## Categories

Every post gets a category, shown as a row of buttons on the site.

- **Automatic:** `scripts/categories.json` lists words for each category. The robot looks for them in the caption,
  the creator's username and name, and picks the best match. Posts it can't place take their creator's usual category,
  otherwise **Other**. Edit that file on GitHub to add words, rename categories or add new ones.
- **By hand:** open `data/saved.csv`, type a category in the **Category** column for any post, and commit.
  What you type always wins over the automatic guess.
- **Weekly prompt:** Claude picks a category for each new save by looking at the post.

## Run it on your computer instead

```bash
python3 scripts/merge.py && python3 scripts/build.py
```

Then open `site/index.html` in Chrome.
