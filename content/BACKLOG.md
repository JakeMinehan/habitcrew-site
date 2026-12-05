# Blog backlog

Planned posts, in priority order. The drafting agent takes the **first row whose status is `planned`** (see AGENT_INSTRUCTIONS.md). To change priority, move rows up or down.

**Status values**

- `planned`: not started.
- `drafted`: a draft is open as a pull request from the branch `blog/<slug>`.
- `published`: merged into main and live at `https://habitcrew.co/blog/<slug>/`.

**Columns**

- **Slug** becomes the URL and the file name (`_blog/<slug>.md`). Keep years out of slugs so a post can be refreshed without changing its URL.
- **Target keyword** is a first guess. Check it in a keyword tool before the post is drafted if you can.
- **Post type** is `comparison`, `alternatives` or `guide` (structures are in STYLE_GUIDE.md). "Best X" roundups use `alternatives`.

| # | Title (working) | Slug | Target keyword | Post type | Status | Notes |
|---|---|---|---|---|---|---|
| 1 | HabitShare alternatives | habitshare-alternatives | habitshare alternatives | alternatives | drafted | Draft on branch blog/habitshare-alternatives |
| 2 | Habitica vs HabitCrew | habitica-vs-habitcrew | habitica vs habitcrew | comparison | planned | |
| 3 | Best habit tracker apps to use with friends (2026) | best-habit-tracker-apps-with-friends | best habit tracker apps with friends | alternatives | planned | "Best X" list: fill in `list_items` |
| 4 | Best habit tracker for couples | best-habit-tracker-for-couples | best habit tracker for couples | alternatives | planned | "Best X" list: fill in `list_items` |
| 5 | Accountability app for gym buddies | accountability-app-for-gym-buddies | accountability app for gym buddies | guide | planned | |
| 6 | How to build habits with friends | how-to-build-habits-with-friends | how to build habits with friends | guide | planned | |
