# LetterLoom — working agreement

## Commit and push without asking

When a change is finished and verified, stage everything, commit with a clear
descriptive message and push to `origin main` in the same turn. Do not ask for
approval or confirmation first, and do not stop at the commit waiting for a
go-ahead.

- Never force push, and never rewrite or drop commits that are already on the
  remote.
- If a push fails, report the exact error and then fix what can be fixed:
  authentication, a rejected non-fast-forward (fetch and merge or rebase, never
  force), or a branch rule that requires a different flow. If something needs a
  credential, a repository setting or a decision that is not mine to make, say
  precisely what is required and leave the commit in place.
- Commit messages say why the change was made, not just what changed, and end
  with the attribution footer used by the previous commits in this repository.

## Build before committing

The site is generated, so run the full chain after any change to a template,
shared CSS, `seo_build.py` or `build_pages.py`, and commit the regenerated
files with the source change:

    python build_guides.py && python build_i18n_pages.py && python build_pages.py \
      && python seo_build.py && python build_i18n.py && python seo_build.py \
      && python seo_build.py --audit && python check_links.py

`seo_build.py --audit` must report 0 issues, and `check_links.py` must report 0
broken internal links, 0 images without alt text and 0 indexable pages missing
from the sitemap. The audit counts the localized `/<code>/` pages from
`i18n/localized.json` and validates each one (lang/dir, canonical, hreflang,
JSON-LD, single h1, footer, no notice, translated body), so a new language
cannot ship half-built without failing this step. Files are stored with LF
endings.

## After deploying

`python indexnow.py` submits the sitemap URLs to Bing, Yahoo and the other
IndexNow participants. The key file at the site root must stay committed and
publicly readable.

## Scope

Keep the existing design. `BUILD.md` documents the architecture, the language
system and the manual steps that live outside the repository (Search Console,
Bing Webmaster Tools, AdSense consent messages).
