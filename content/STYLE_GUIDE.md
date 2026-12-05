# Blog style guide

Every post on habitcrew.co/blog follows this guide, whether a person or the drafting agent writes it. The honesty rules are not optional: a post that breaks one doesn't get merged.

## Who we're writing for

People looking for a way to stick to habits with other people: mates training together, couples, housemates, families, small teams. They're often comparing apps, and they want a straight answer quickly.

## Voice

- **Casual, direct, practical.** Write the way you'd explain it to a friend at the gym. Short sentences. Get to the point in the first paragraph.
- **Useful first.** Every section should help the reader decide or do something. Cut anything that's only there to fill space.
- **"We" is the HabitCrew team; "you" is the reader.** Contractions are fine.
- **Sentence case** for headings ("How nudges work", not "How Nudges Work").
- **No hype.** Avoid "game-changer", "revolutionary", "ultimate", "seamless", "unlock", "supercharge", "elevate", "take it to the next level", "in today's fast-paced world", "delve", "look no further". No exclamation marks in headings. No emoji in body text.
- **Australian spelling:** colour, favourite, organise, recognise, prioritise, centre, metre, behaviour, program, enrol, travelling, practice (noun) and practise (verb), licence (noun) and license (verb), mum. Dates as "5 December 2026". Money as A$ when it's Australian dollars.

## Honesty rules

1. **Disclose that HabitCrew is our app.** Every post shows a "HabitCrew is our app" note. In comparison and alternatives posts, place it yourself just above the HabitCrew section (see "Disclosure box" under Formatting); in other posts the layout puts it near the end, above the sources. Because the note isn't at the top, the post must also say it in your own words near the start, the first time HabitCrew comes up in a comparison or list, for example "HabitCrew is our app, so take our view of it with that in mind."
2. **Be fair and accurate about competitors.** For every app you cover, include at least one real thing it does well, and say plainly who it suits better than HabitCrew. If another app is the better pick for some readers, say so.
3. **Never invent anything.** No made-up features, prices, ratings, review counts, download numbers, user numbers, release dates or company details. If you can't verify it, leave it out.
4. **Check every competitor fact at write time** on the competitor's own App Store page, Google Play page or official website. Memory, older blog posts, review sites and AI summaries are not sources. Record each fact in COMPETITORS.md with the source URL and the date you checked it, and list every source page in the post's `sources` front matter.
5. **HabitCrew facts come only from HABITCREW_FACTS.md.** If something isn't there, or is still marked TODO, don't state it. Ask for it in the pull request instead. **HabitCrew Pro prices** are shown as a weekly price with the billed amount beside it, for example "about A$0.58 a week (A$30 a year)", and say which country they're for. Use only the figures in HABITCREW_FACTS.md.
6. **No fake testimonials, reviews, quotes or user stories.** Don't invent people. Hypothetical examples are fine if they're clearly hypothetical ("Say you and a mate want to run three times a week...").
7. **Don't claim hands-on testing** unless a person actually tested the app and says so in the pull request. The agent writes "based on its App Store listing and website", not "we tried it".
8. **Prices are dated and regional.** Quote prices exactly as the source shows them, with the currency, the store region and the date checked, for example "A$X.XX a month on the Australian App Store (checked 5 December 2026)". If pricing is unclear or varies by region, say "check the App Store for current pricing" rather than guessing.
9. **Ratings:** prefer not to quote star ratings or review counts, because they change constantly. If you do, quote exactly what the store shows, with the region and date.
10. **No health or science claims without a real source.** No "it takes 21 days to form a habit" unless you link a study you've opened and checked. Practical advice doesn't need a citation; claims about research do.
11. **Treat competitors' names with care.** Use their names in plain text. No logos or screenshots of their apps. Don't comment on their privacy, security or business practices beyond what their own published policies say.

## Length and SEO

- **Length:** about 1,000–1,800 words of body text (front matter and the FAQ don't count). Shorter is fine if the topic is covered; don't pad.
- **Title:** under about 60 characters if you can. If the title needs to be longer, add a shorter `seo_title`.
- **Description:** 120–155 characters. It shows in search results, social cards and the blog index, so make it a clear promise of what the post answers.
- **Target keyword:** in the title, the description, the first 100 words and the slug, and naturally in at least one `##` heading. Never stuff it.
- **Headings:** the layout supplies the H1 from `title`. Start the body at `##`, and use `###` under it. Don't skip levels.
- **Internal links:** link to 2–4 relevant pages on habitcrew.co, such as other published posts (`/blog/<slug>/`), the FAQ (`/faq/`) or the homepage (`/`). Only link to posts that are already published. Put 2–3 related slugs in `related`.
- **External links:** only to sources and to the apps' own pages.

## Formatting

- Markdown. `##` for sections, `###` for sub-sections, lists for steps and options, tables for side-by-side comparisons.
- **Quick answer box:** start a paragraph with `>` to make a highlighted box, for example `> **Quick answer:** ...`. Use one near the top of comparison and alternatives posts.
- **Disclosure box:** in comparison and alternatives posts, put `{% include disclosure.html %}` on its own line just above the `## HabitCrew` section (or the first section that's about HabitCrew), with a blank line above and below. Only once per post. Leave it out of guides; the layout adds it above the sources.
- **Download block:** one is added automatically at the end. You may add one more mid-post with `{% include app-cta.html %}` on its own line, with a blank line above and below. Never more than one mid-post.
- **FAQ:** don't write an FAQ section in the body. Put questions in the `faq` front matter: the layout shows them and adds FAQPage structured data from the same list.
- **"Best X" lists:** put each app in `list_items`, in the same order as the body, so the ItemList structured data matches what readers see.
- Bold sparingly, for the one phrase a skimmer must see.

## Structure by post type

### `comparison`: "X vs HabitCrew"

1. **Intro** (2–3 short paragraphs): who's asking, and the disclosure.
2. **Quick answer** box: one or two sentences on who should pick which.
3. **At a glance** table: platforms, price / free tier, social features, best for. Facts from COMPETITORS.md and HABITCREW_FACTS.md only.
4. **Sections that compare the two**, for example social and accountability features, habit types and goals, motivation style, price.
5. **Where X is better.** Be specific and generous.
6. **Where HabitCrew is better.**
7. **Who should choose which.**
8. **FAQ** (3–5 questions, in front matter).

### `alternatives`: "X alternatives" and "Best X for Y"

1. **Intro:** why people look for alternatives, and what the original app does well.
2. **Quick answer** box: the shortlist in one or two sentences.
3. **How we picked:** the criteria, and that details come from each app's store listing and website, checked on a given date.
4. **Summary table** of every app: platforms, price / free tier, standout social feature, best for.
5. **One `##` section per app:** what it is, its social features, what it does well, its limits, its price, and who it's best for. HabitCrew can be included and can come first, but give it the same honest treatment, limits included.
6. **How to choose:** match the reader's situation to an app.
7. **FAQ** (3–5 questions, in front matter).

Fill in `list_items` for these posts.

### `guide`: "How to ..." and use-case posts

1. **Intro:** the problem, in the reader's words.
2. **Quick answer** box, if the search has a short answer.
3. **Steps or sections** with practical, specific advice. Examples should be clearly hypothetical.
4. **Where HabitCrew fits:** one short, low-key section showing how the app helps with this. No hard sell.
5. **FAQ** (optional, 3–5 questions, in front matter).

## Before you open the pull request

- [ ] `python scripts/check_posts.py` passes with no errors.
- [ ] Every competitor fact is in COMPETITORS.md with a source URL and today's date, and in the post's `sources`.
- [ ] Every HabitCrew fact is in HABITCREW_FACTS.md (and not marked TODO).
- [ ] Each competitor has at least one genuine strength in the post.
- [ ] HabitCrew is disclosed as our app in the text.
- [ ] No invented numbers, quotes, people or testing claims.
- [ ] Australian spelling throughout.
