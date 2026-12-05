---
# Copy this file to _blog/<slug>.md, fill in every field, and delete these
# comment lines. Keep the field names as they are. Never add a `published:`
# field: Jekyll uses that name to hide a post.

title: "TODO: the headline, shown as the page's H1"
# seo_title: "TODO: optional shorter <title> (under ~60 characters) if the title is long"
description: "TODO: 120 to 155 characters. Shown in search results, social cards and the blog index."
slug: TODO-the-slug        # must match the file name; the post is served at /blog/<slug>/
date: TODO-YYYY-MM-DD      # first published
updated: TODO-YYYY-MM-DD   # last meaningful change; shown as "Last updated"
keyword: "TODO: target keyword"
post_type: TODO            # comparison | alternatives | guide

# Every other app named in the post, spelled exactly as in content/COMPETITORS.md.
# Write `competitors: []` for a guide that names no other apps.
competitors:
  - TODO App Name

# Every page used for facts about other apps, with the date it was checked.
sources:
  - title: "TODO App Name on the App Store"
    url: TODO
    checked: TODO-YYYY-MM-DD

# 2 or 3 slugs of other posts for the "Keep reading" section.
related:
  - TODO-other-slug

# Questions for the FAQ section, which also become FAQPage structured data.
# Answers can use Markdown links. Optional for guides; delete the field if unused.
faq:
  - q: "TODO: question?"
    a: "TODO: answer."

# Alternatives and "best X" posts only: every app, in the order it appears in
# the body. Becomes ItemList structured data. Delete the field for other posts.
list_items:
  - name: HabitCrew
    url: https://habitcrew.co/
  - name: TODO App Name
    url: TODO

# Optional share image, 1200 x 630, saved in /assets/blog/. Without one, the
# app icon is used.
# image: /assets/blog/TODO.png
# image_alt: "TODO"
---

{% comment %}
  Delete every comment block like this one before committing.

  The layout already adds the H1 (from title), the dates, the "HabitCrew is our
  app" note, the FAQ (from faq), Sources (from sources), a download block at the
  end and "Keep reading" (from related). Don't write any of those here.

  Start at ## headings. Follow the structure for this post_type in
  content/STYLE_GUIDE.md. Aim for about 1,000 to 1,800 words.
{% endcomment %}

TODO: opening paragraph. Say who this is for and what it answers, with the target keyword in the first 100 words. If the post compares apps, say that HabitCrew is our app.

> **Quick answer:** TODO: one or two sentences that answer the search directly.

## TODO: first section heading

TODO

{% comment %}
  A comparison table looks like this. Facts only from COMPETITORS.md and
  HABITCREW_FACTS.md.

  |                   | HabitCrew | Other app |
  |-------------------|-----------|-----------|
  | Platforms         | ...       | ...       |
  | Price / free tier | ...       | ...       |
  | Group features    | ...       | ...       |
  | Best for          | ...       | ...       |
{% endcomment %}

{% comment %}
  Comparison and alternatives posts: keep the line below and move it to just
  above the HabitCrew section, with a blank line above and below. Guides:
  delete it, and the layout shows the note above the sources instead.
{% endcomment %}

{% include disclosure.html %}

## TODO: next section heading

TODO

{% comment %}
  Optional extra download block partway through a long post. Delete the line
  below for a short post. Keep it on its own line with a blank line above and
  below. Never more than one of these.
{% endcomment %}

{% include app-cta.html %}

## TODO: last section heading

TODO
