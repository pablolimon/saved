# Weekly update prompt for Claude (with Claude in Chrome)

Paste everything below the line into Claude, or save it as a weekly scheduled task.

---

Update my saved Instagram posts website. Use Claude in Chrome, where I'm already logged in to Instagram and GitHub.

**1. Find out what I already have**
Open https://raw.githubusercontent.com/pablolimon/saved/main/data/saved.csv and note the post codes in the `Link` column (the part after `/p/` or `/reel/`, e.g. `Dg0BQGDAif1`). The first rows are my most recent saves.

**2. Collect my new saves**
Open Instagram in a new tab, go to my profile, then **Saved → All posts** (https://www.instagram.com/<my-username>/saved/all-posts/). The grid shows my most recent save first. Going from the top, collect the link of each post. **Stop as soon as you reach 3 posts in a row that are already in the CSV** — everything before that is new. Scroll slowly, like a person would. Don't like, comment, unsave or follow anything. If there are no new saves, tell me and stop.

**3. Get the details of each new post**
Open each new post (max 60 per run, oldest ones last) and note: creator username, creator display name, caption (first 400 characters, on one line), date posted (YYYY-MM-DD), type (`Reel`, `Carousel with video`, or `Video` — use `Reel` for reels, `Carousel with video` for posts with several slides, `Video` for single videos/images), length in seconds if shown, views if shown, likes if shown, and a **category** — pick the one that fits best from: `3D & Motion`, `Art & Design`, `Film & Ads`, `Fashion & Beauty`, `Sports & Fitness`, `Tech & AI`, `Music`, `Food`, `Travel & Places`, `Girls`, `Other` (look at the post itself, not only the caption). Leave a field empty if you can't see it. Wait a few seconds between posts.

**4. Make the CSV**
Build a CSV with exactly this header row:

```
Year,Month,Day,Date posted,Creator,Creator name,Caption,Link,Type,Length (sec),Views,Likes,Save order (1 = most recent save),Category
```

- One row per new post, most recent save first.
- `Year`, `Month` (full English month name), `Day` come from the date posted.
- `Link` is the full post link, like `https://www.instagram.com/reel/Dg0BQGDAif1/`.
- `Save order` is 1 for the newest save, 2 for the next, and so on.
- Put any field that contains a comma or quote inside double quotes, and double any quotes inside it.

**5. Upload it to the website**
Open https://github.com/pablolimon/saved/new/main/inbox, name the file `saves-YYYY-MM-DD.csv` with today's date, paste the CSV into the editor, and click **Commit changes → Commit changes**.

**6. Check it worked**
Open https://github.com/pablolimon/saved/actions and wait until the newest "Update saved posts" run has a green tick (about 1–2 minutes). Then open https://pablolimon.github.io/saved/ and check the **New this week** button lists the new posts.

**7. Report back**
Tell me how many new saves you added, list their creators, and give me the site link. If anything failed (Instagram asked me to log in, a red ❌ in Actions, etc.), stop and tell me exactly what you saw.
