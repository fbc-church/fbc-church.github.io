# One-time setup (for the website caretaker)

This is done **once**. Afterwards, everyday updates use the forms described in `EDITING-GUIDE.md`.

**Cost:** $0 for hosting and editing. The domain renewal at GoDaddy continues as now.

| Piece | Service | Cost |
| --- | --- | --- |
| Hosting | GitHub Pages | Free |
| Editing forms | Pages CMS (pagescms.org) | Free |
| Domain name | GoDaddy (unchanged) | Existing renewal |

## 1. Create the church's GitHub account (about 10 minutes)

1. Go to https://github.com/signup and create an account using a **church email address**, not a personal one.
   Suggested account name: `freedombaptistwny`.
2. Turn on two-step verification (Settings → Password and authentication).
3. Give a second trusted person recovery access. Store the password in a password manager.

## 2. Upload the website (about 15 minutes)

A clean copy of the website, ready to upload, is in the folder
**`Upload to GitHub/freedombaptistwny.github.io`** (next to the
`freedom-baptist-site` folder). Use that copy, not the working folder.

### Option A (easiest): GitHub Desktop

GitHub Desktop is a free app that uploads the whole folder for you, hidden files
included.

1. Download **GitHub Desktop** from https://desktop.github.com, install it and **sign in with the church's GitHub account**.
2. Menu **File → Add Local Repository…** → click **Choose…** → select the folder `freedombaptistwny.github.io` inside `Upload to GitHub` → **Add Repository**.
3. It says the folder "does not appear to be a Git repository". Click the blue link **create a repository** there. Keep the name `freedombaptistwny.github.io`, then click **Create Repository**.
4. Click **Publish repository** at the top. **Untick** "Keep this code private" (GitHub Pages is free only for public websites). Click **Publish Repository**.
5. Continue at "Switch on the website" below.

### Option B: upload in the web browser

1. Signed in as the church account, click **+** → **New repository**.
2. Name it exactly **`freedombaptistwny.github.io`**. Choose **Public**. Click **Create repository**.
3. Click **uploading an existing file**.
4. Open the `Upload to GitHub/freedombaptistwny.github.io` folder in Finder and press **Cmd + Shift + .** (period) so the hidden files `.pages.yml` and `.gitignore` appear. **`.pages.yml` is essential**: without it the editing forms will not work.
5. Select everything inside the folder (Cmd + A) and drag it onto the GitHub page. Wait until every file is listed, then click **Commit changes**.
6. Check that `.pages.yml` appears in the file list on GitHub. If it doesn't, repeat steps 4 and 5 with just that file.

### Switch on the website

1. On GitHub, open the repository and go to **Settings → Pages**. Under *Build and deployment*, choose **Deploy from a branch**, branch **main**, folder **/ (root)**. Save.
2. After about 2 minutes the site is live at **https://freedombaptistwny.github.io**. It is in Draft mode: it shows a yellow "draft" note and asks search engines not to list it.

> If you name the repository something else, the address becomes `https://<account>.github.io/<name>/` and you must set `baseurl: "/<name>"` in `_config.yml` until the custom domain is connected.

After this one-time upload, **all changes are made through the forms** (step 3).
The `Upload to GitHub` folder is not needed again and can be deleted.

## 3. Turn on the editing forms (about 5 minutes)

1. Go to https://app.pagescms.org and **Sign in with GitHub** using the church account. Allow access to the website repository.
2. Open the website. You should see the sections listed in `EDITING-GUIDE.md`.
3. Invite editors: open **Collaborators** in Pages CMS and add their email addresses. They get an emailed link and **do not need a GitHub account**.
   Invite only a few trusted people: anyone invited can change or delete anything in the forms.

Test it: change a service time, save, wait a few minutes and check the site. Change it back.

## 4. Elders review (before going live)

Share the `github.io` address with the elders. Work through `FOR-THE-ELDERS.md`. Fill in the missing pieces through the forms as they are approved.

## 5. Connect www.freedombaptistwny.com (about 30 minutes, plus waiting)

**Do not cancel Wix until the end of this step.** Documents and pictures on the old site stop working when Wix closes, so first download everything you want to keep (logo, photos, documents).

1. In GoDaddy, write down (or screenshot) every current DNS record for the domain.
2. In GitHub, verify the domain: your account picture → **Settings → Pages → Add a domain**, enter `freedombaptistwny.com`, and add the TXT record it shows you in GoDaddy. Click Verify.
3. In the repository, **Settings → Pages → Custom domain**: enter `www.freedombaptistwny.com` and save.
4. In GoDaddy → DNS for the domain:
   - Delete the existing **A** records for `@` and the existing `www` record (only those).
   - Add four **A** records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - Add a **CNAME** record: name `www`, value `freedombaptistwny.github.io`
   - **Leave any MX (email) and TXT records alone.**
   - Double-check these numbers against GitHub's help page "Managing a custom domain for your GitHub Pages site" on the day you do it.
5. Wait (up to a day). When GitHub shows the certificate is ready, tick **Enforce HTTPS**.
6. Test every page and the old addresses (`/about-3`, `/general-4`, `/general-7`, `/contact-8`, `/conference`). They forward to the new pages automatically.
7. Then cancel Wix, and check its renewal date so it does not bill again.

## 6. Launch day

In Pages CMS → **Church details and times**, switch **Draft mode OFF** and save. That single switch:

- removes the yellow draft note,
- hides every gray photo box and dashed "still needed" box,
- lets search engines list the site.

Then: test on an iPhone, an Android phone and a computer; ask an older member to find the Sunday service time; submit the site at https://search.google.com/search-console; update the church's Google Business Profile so the address, phone and times match.

## For a developer: previewing on a computer

```
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000. GitHub Pages builds the live site by itself; no build step is needed to publish.

### How the site is organized

```
_config.yml            technical settings (rarely changed)
.pages.yml             which forms editors see in Pages CMS
_data/settings.yml     name, address, phone, email, service times, banner, Draft mode, verse pop-ups
_data/events.yml       weekly and upcoming events
_data/elders.yml       Our Staff
_data/conference.yml   Conference page
_data/photos.yml       photos at the top of every page
_data/text.yml         What to Expect, Catechism introduction
_data/solas.yml        Five Solas pop-up notes
*.html (top level)     the pages; fixed text such as the covenant lives here
_layouts/ _includes/   shared page frame and pieces
assets/                styles, fonts (hosted with the site), script, icon
media/                 uploaded photos
documents/             constitution PDF and other downloads
tools/                 scripts that make the Constitution, 1689 Confession and Catechism pages (see tools/README.md)
```

Design rules (colors, type, no carousels or pop-up windows, no tracking) follow the designer package plan. Bible verse pop-ups come from Blue Letter Bible's ScriptTagger (https://www.blueletterbible.org/webtools/BLB_ScriptTagger.cfm), loaded in `_layouts/default.html` and switched on or off in the forms. Old Wix addresses redirect via the `jekyll-redirect-from` plugin, which GitHub Pages supports. The sermon player shows the newest video's thumbnail and title (fetched from YouTube's public oEmbed address, no cookies) and loads the YouTube player (privacy-enhanced mode) only after a visitor taps Play.
