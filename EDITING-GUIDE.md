# How to edit and schedule a page

Open `https://www.controllertoday.com/admin/` on a laptop or phone and sign in with your GitHub token (see README.md). Every save goes to GitHub and the site rebuilds within a few minutes. Pages scheduled for a later day stay hidden until that morning's rebuild.

## What's in the editor

| Section | What you edit there |
|---|---|
| Articles and guides | Every guide, pillar guide, feature, long wiki page and software comparison page |
| News | Every news story, including the 2026 archive |
| Controller Wiki | The 79 short entries and any new ones |
| Jobs, moves, tools and schedule | Jobs list, On the Move, Key dates, Software guide, Templates pages, and the go-live days for pages that aren't articles |

## Edit a page

1. Open the section, find the page (search box at the top), and tap it.
2. Change the text. In the Article box, keep **Markdown** mode on (it's the default) so tables, links and the sponsor box stay intact. `## ` starts a subheading, `**bold**`, `[link text](https://...)`.
3. Tap **Save**. The change is live after the next rebuild, a few minutes later.

## Write a new article or news story

1. Tap **New** in Articles or News.
2. Fill in the headline, page address (lower case, hyphens; news addresses start with `news-`), topic, standfirst and search keyword.
3. Write the story. End with a `## Sources` section that links each source.
4. Leave **Go-live day** at 1 to publish on the next rebuild, or set a later day.
5. Save.

Keep to the site's rules: a source link beside every fact, no invented quotes or dates, the keyword in the headline, the address, the first 100 words and one subheading, and a search title of 30 to 60 characters.

## Schedule a page

**Go-live day** counts from launch day, which is day 1. Launch day was December 22, 2026, so a page with day 10 appeared on December 31. After launch, every page already past its day stays live, and a new page with day 1 appears the next morning. To hold back a page that's already scheduled, give it a higher day number.

For templates, the Key dates page, the Software guide, the Controller Wiki page and wiki groups, the days are in **Jobs, moves, tools and schedule > Launch schedule**.

## Add a picture

In an article or news story, tap **Picture**, upload a landscape image at least 1200 pixels wide, and fill in the description and credit. Use only pictures you have the right to use, and no photos of real people without their permission.

## Jobs and On the Move

Add a row, fill in each field, and update the "checked" date when you recheck every posting. Each move needs a link to the company's own filing or announcement.

## What the editor can't change

- **About, Advertise, Contact, Contribute, Privacy and Terms:** their text is in the build code. Ask for changes, or edit `build/stages.py` on GitHub.
- **The homepage layout, menu and design.**
- **Template files themselves** (the Excel and Word downloads): upload a new file to `site/assets/templates/` on GitHub, then put its file name in the Templates section.
- **The Number of the week and the sample Briefing issue.**
