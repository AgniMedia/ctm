# Controller Today

Source for [www.controllertoday.com](https://www.controllertoday.com): news, guides, jobs and appointments for in-house accounting teams at US companies with $50M to $2B in revenue.

## How the site runs

- **Hosting:** GitHub Pages, deployed by GitHub Actions. Custom domain `www.controllertoday.com`, HTTPS on.
- **Daily build:** `.github/workflows/daily-build.yml` runs every day at 11:17 UTC and on every push to `main`. It builds the site, refuses to deploy if any link is broken, deploys, then pings IndexNow (Bing and others) with pages that are new that day.
- **Keep-alive:** `.github/workflows/keepalive.yml` commits on the 1st of each month so GitHub doesn't switch off the scheduled build after 60 days without activity.
- **Repository variables** (Settings > Secrets and variables > Actions > Variables): `LAUNCH_DATE=2026-12-22`, `SITE_URL=https://www.controllertoday.com`.

## Staggered launch

Launch day (2026-12-22) is day 1. Every page has a go-live day: in each article's front matter, or in `build/data/launch.yml` for other pages. The build only includes pages whose day has come and removes links to the rest. Everything is live by day 28 (2027-01-18). A new page with day 1 appears on the next build.

## Where things are

| Path | What it holds |
|---|---|
| `build/content/*.md` | Articles and guides |
| `build/content/news/*.md` | News stories |
| `build/data/wiki/*.yml` | Controller Wiki entries |
| `build/data/*.yml` | On the Move, Jobs, Key dates, Software guide, Templates, launch schedule |
| `build/build.py` | Page shell, homepage, header, footer, sign-up boxes, sitemaps, feed |
| `build/stages.py` | Every other page type, plus About, Advertise, Contact, Contribute, Privacy and Terms copy |
| `build/admin/` | The web editor (Sveltia CMS), served at `/admin` |
| `build/templates_gen.py`, `build/resume_template_gen.py` | Regenerate the Excel and Word downloads in `site/assets/templates/` |
| `site/assets/` | CSS, scripts, self-hosted Inter font, photos, icons, downloads |
| `site-live/` | Build output (not stored in the repository) |

## Checking a build locally

```
pip install markdown pyyaml
cd build
CT_START=2026-12-22 CT_LIVE_DATE=2027-01-18 CT_SITE_URL=https://www.controllertoday.com python3 build.py
python3 live_check.py
```

`live_check.py` must report `broken 0`. Change `CT_LIVE_DATE` to see the site as it will look on any day. This publishes nothing.

## Editing

See [EDITING-GUIDE.md](EDITING-GUIDE.md). Short version: open `https://www.controllertoday.com/admin/`, sign in with a fine-grained GitHub token that has Contents read and write on this repository only, edit, save. Each save triggers a rebuild. You can also edit the files directly and push to `main`.

Photo sources and licences are listed in [PHOTO-CREDITS.md](PHOTO-CREDITS.md).
