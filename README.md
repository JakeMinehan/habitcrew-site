# habitcrew.co

The HabitCrew marketing site, served by GitHub Pages from `main`.

- **Hand-written pages:** `index.html`, `faq/`, `support/`, `privacy/`, `terms/`, `get/`, `old/`. Plain HTML with their CSS inline. Jekyll copies them through untouched.
- **Blog:** built by Jekyll, which GitHub Pages runs on every push.

## Blog

| Path | What it is |
|---|---|
| `_blog/<slug>.md` | One post: Markdown with front matter. Served at `/blog/<slug>/`. |
| `blog/index.html` | The blog index at `/blog/`, newest first. Hidden from search engines until the first post is live. |
| `_layouts/post.html` | The post page: header with dates, body, FAQ, sources, download block, related posts. Adds the disclosure note above the sources if the post hasn't placed it. |
| `_includes/disclosure.html` | The "HabitCrew is our app" note. Comparison and alternatives posts place it above their HabitCrew section with `{% include disclosure.html %}`. |
| `_layouts/base.html` | Shared page shell: head tags, nav, footer. |
| `_includes/seo.html` | Title, description, canonical, Open Graph and Twitter tags, JSON-LD (Article, BreadcrumbList, FAQPage, ItemList). |
| `_includes/app-cta.html` | The App Store / Google Play download block. Add one mid-post with `{% include app-cta.html %}`. |
| `assets/css/blog.css` | Blog styles, copied from the homepage design. |
| `sitemap.xml`, `llms.txt` | Rebuilt on every deploy; posts are added automatically. |
| `content/` | Planning files for writing posts (not published): backlog, style guide, facts, post template, agent instructions. |
| `scripts/check_posts.py` | Checks posts for missing fields, broken links and style-guide rules. |

### Add a post

1. Copy `content/POST_TEMPLATE.md` to `_blog/<slug>.md` and fill it in, following `content/STYLE_GUIDE.md`.
2. Run `python scripts/check_posts.py` and fix any errors.
3. Preview it (below), then open a pull request into `main`. It goes live when the pull request is merged.

### Preview locally

One-time setup on Windows:

1. Install Ruby 3.3 with Devkit: `winget install RubyInstallerTeam.RubyWithDevKit.3.3` (or the installer from https://rubyinstaller.org/).
2. Open a new terminal and set up its build tools: `ridk install 2 3`.
3. Add the OpenSSL headers one of GitHub Pages' gems compiles against: `ridk exec pacman -S --needed mingw-w64-ucrt-x86_64-openssl`.
4. In this folder, run `bundle install`.

Then, each time:

```sh
bundle exec jekyll serve --livereload
```

Open http://localhost:4000/blog/. Pages rebuild when you save. To preview a draft from a pull request, check out its branch first (`git checkout blog/<slug>`). Add `--future` to see a post dated in the future.
