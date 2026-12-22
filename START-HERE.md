# Putting Controller Today on GitHub

This folder holds the site's source: the content, the build script, photos and the daily build job.
The finished pages are not included, because GitHub rebuilds them every morning.

## Easiest way: GitHub Desktop (free, about 15 minutes)

GitHub's website only takes 100 files per upload and this folder has about 290,
so the free GitHub Desktop app is the simplest route.

1. Unzip this file on your computer. Keep the folder name `controller-today`.
2. Install GitHub Desktop from desktop.github.com and sign in with your GitHub account.
3. In GitHub Desktop: File > Add local repository, pick the `controller-today` folder.
   When it says the folder isn't a repository yet, click "create a repository" and then "Create repository".
4. Click "Publish repository". UNTICK "Keep this code private" (GitHub Pages is free only for public repositories; private needs GitHub Pro). Click Publish.

That uploads everything, including the hidden `.github` folder that holds the daily build job.

## Then

Follow LAUNCH-SETUP.md from step 2 (turn on GitHub Pages, add LAUNCH_DATE and SITE_URL,
point the domain, run the build once), then the editor steps.

## If the daily build doesn't appear on the Actions tab

The hidden `.github` folder didn't upload. On GitHub, choose Add file > Create new file,
type `.github/workflows/daily-build.yml` as the name, paste in the contents of
WORKFLOW-COPY-daily-build.yml from this folder, and commit.
