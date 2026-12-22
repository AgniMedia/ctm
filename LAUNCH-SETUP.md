# Switching on the staggered launch

The site rebuilds itself each morning. Every page has a go-live day (in each article's details, or in `build/data/launch.yml` for other pages); the daily build only includes pages whose day has come, and removes links to the rest.

## One-time setup (about an hour)

1. **Put this folder in a GitHub repository** (private is fine). Include `build/`, `site/assets/` and `.github/`. Leave out `site/`'s HTML pages, `site-live/`, `previews/` and the zip; they are rebuilt. The editor needs the repository on GitHub, so this step comes first.
2. **Turn on GitHub Pages:** Settings > Pages > Source: GitHub Actions.
3. **Add two repository variables** (Settings > Secrets and variables > Actions > Variables):
   - `LAUNCH_DATE`: launch day as YYYY-MM-DD. A Monday works best.
   - `SITE_URL`: the real address, such as `https://www.controllertoday.com`.
4. **Point the domain at GitHub Pages:** Settings > Pages > Custom domain, then add the DNS records GitHub shows at your domain registrar.
5. **Run it once by hand** (Actions tab > Daily site build > Run workflow) to check it finishes. Before launch day it builds nothing and stops cleanly.

After that it runs every day at 6 AM New York time (7 AM during daylight saving time) and on every push.

## Turning on the editor (about 10 minutes, after the repository exists)

The editor is Sveltia CMS, free and open source. It lives at `/admin` on your site and saves straight to the GitHub repository; each save triggers a rebuild.

1. **Name your repository in the editor:** open `build/admin/config.yml` and replace `OWNER/REPO` with your repository, such as `sd/controller-today`. Replace `https://controllertoday.example` with your address too. Commit the change.
2. **Make a sign-in token:** on GitHub, go to Settings > Developer settings > Personal access tokens > Fine-grained tokens > Generate new token. Give it access to this one repository only, with **Contents: Read and write** permission. Set an expiry date you'll remember. Copy the token.
3. **Sign in:** open `https://YOUR-DOMAIN/admin/`, choose **Sign in with Token**, and paste it. The browser remembers it, so you do this once per device. Keep the token private, like a password.
4. **Optional, for a "Sign in with GitHub" button instead of a token:** deploy the free `sveltia-cms-auth` worker on Cloudflare, create a GitHub OAuth app pointing to it, and add its address as `base_url` in `config.yml`. Only worth it if other people will edit.

See EDITING-GUIDE.md for how to edit and schedule pages.

## Adding new content after launch

Use the editor at `/admin`, or add a `.md` file in `build/content/` (articles) or `build/content/news/` (news) and push. A new page goes live on the next build unless you give it a later go-live day.

## Checking a day before it happens

```
cd build
CT_START=2027-01-11 CT_LIVE_DATE=2027-01-20 python3 build.py
python3 live_check.py
```
The result is in `site-live/`. This publishes nothing.

## Using Cloudflare Pages or Netlify instead

Use the same build command with the same three settings (`CT_START`, `CT_LIVE_DATE` as today's date, `CT_SITE_URL`), publish the `site-live` folder, and add a daily build hook on a schedule.
