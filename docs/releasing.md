# Releasing the handbook

A release of biology-handbook is a tag `vX.Y.Z` on main with the PDF and the EPUB of each volume that has a finished chapter, in English and in Vietnamese. `bhb release` builds the books and uploads them.

## When to release

- **Patch** `v0.x.y`: when merged pull requests give the reader something new, and at least once a week while chapters are being written (K22). A patch takes main as it is that day. It does not wait for an open pull request or a new `bhb`.
- **Minor** `v0.x.0`: when all lines of the tracking issue of a milestone are ticked ([plan/49-milestones.md](plan/49-milestones.md)). A minor with a finished volume needs the definition of done of [quality.md](quality.md).
- **v1.0.0**: when a second reader has read the ten first-year volumes.
- Do not release from a branch. Do not release when `bhb check` gives a fault on main: fix it first. Two kinds of fault do not stop a release, and the notes list them: a page budget (B001, B002), and in a patch release a chapter in progress (S002).
- Do not release with an open `safety` or `biosecurity` issue on a chapter that the release contains. Take the chapter out, or fix it first.

A volume that is not complete says on its cover which chapters it has.

## The files

Each volume with at least one written chapter gets four files, with no version in the name:

- `<code>-<slug>.pdf` and `<code>-<slug>.epub`, as `C1-cell-biology.pdf`
- `<code>-<slug>-vi.pdf` and `<code>-<slug>-vi.epub`, as `C1-cell-biology-vi.pdf`

The Vietnamese files come only when every file of the volume is translated and `bhb check --lang vi` gives no fault. The link `https://github.com/tamnd/biology-handbook/releases/latest/download/<file>` always gives the newest file.

## Before you release

1. Check the cited papers for corrections and retractions at Crossref and Europe PMC. A new retraction stops the release until a person reads it. `bhb` will do this step in a later version.
2. Check that each lab in the new chapters was tried, or that its example data have the label "simulated data".
3. Check that each volume in shelves B, H, T and X has its reading under the [content policy](content-policy.md).
4. Check the readers of the Vietnamese text. When no person who teaches biology in Vietnamese has read a volume, the notes say so.

## Steps

1. Pick the version. Read the last tag with `git tag --sort=-v:refname | head -1`.
2. Open a pull request that moves the entries of `## Unreleased` in `CHANGELOG.md` to a new section `## [X.Y.Z] - YYYY-MM-DD`. Name the merged chapter pull requests. Merge it.
3. When the release needs a new `bhb`, release biology-agent first. Then open a pull request that changes `agent_version` in `EDITION`, with the result of `bhb check` against the new pin. Merge it.
4. On your computer, in a checkout of biology-agent at the tag that `EDITION` pins, run:

   ```sh
   uv run bhb release vX.Y.Z --remote server3 --volume all
   ```

   The command runs `bhb check` and the builds on server3, in a clean clone of the handbook at main (or at the tag, if it exists). It takes back the files and uploads them with `gh release create`. The notes come from the section of `CHANGELOG.md`, the table of the volumes, the written chapters and the open issues with the label `doubt`.
5. To see the books before you upload them, add `--dry-run`. The files are then in `~/.cache/bhb/release/X.Y.Z/`.
6. Look at the release page. Check that each file is there and opens. Look at the pictures of the new chapters in one PDF of each language.
7. The website follows the release after the author approves its first deploy. Until then, a release has no site step.

## Rules

- Each chapter pull request adds its own line to `## Unreleased` in `CHANGELOG.md`, with its number.
- Build only on server3 or server4, or on server1 for a small job. Never build on a laptop, and never on a rented host (K23).
- server4 is shared. Work there only in `~/biology/`, with few jobs at a time, and remove old build folders of this project after the release.
- The server needs no GitHub login and no secret. Only your computer runs `gh`.
- The server folder is `~/biology/release/`. The file `~/biology/release/env.sh` there puts pandoc, Tectonic and uv on PATH. On a loaded server, set `BHB_JOBS=2` there.
- A tag that is on another commit stops the release. Pick the next version.
- A release that exists on the same commit gets its files and notes replaced. Use this to fix a bad upload.
- A passage that came out under the content policy is named in the notes only as "removed under the content policy". Release the fix at once, and ask the owner whether the old files must go.

## Prebuild the books

A release builds only the books whose inputs changed, and takes the others from the book store of `bhb`. `scripts/prebuild.sh` fills that store before the release. Run it after merges.

```sh
scripts/prebuild.sh --version 0.1.5             # main, in English and Vietnamese, all the volumes with a chapter
scripts/prebuild.sh --version 0.1.5 --langs en  # English only
```

The script makes a clean clone of the handbook at main in its work folder (`$BHB_PREBUILD_DIR`, else `$XDG_CACHE_HOME/bhb/prebuild`) and builds each language. It fills the book store (`$BHB_BOOK_DIR`, else `$XDG_CACHE_HOME/bhb/books`). Then it runs the checks of the release and keeps their results in the store of checks (`$BHB_CHECK_DIR`, else `$XDG_CACHE_HOME/bhb/check`). Only one prebuild runs at a time in a work folder.

Give the version of the next release with `--version`, without the `v`. A book from the store keeps the version and the date that its build printed in it. When the release is on another day, give its date with `--date` too.

A prebuild helps a release only when both use the same store and the same `bhb`. `bhb release --remote server3` uses the store and the `bhb` in `~/biology/release/`. So the person who releases runs the prebuild there with the same settings:

```sh
. ~/biology/release/env.sh
XDG_CACHE_HOME=~/biology/release/cache BHB_AGENT=~/biology/release/agent scripts/prebuild.sh --version 0.1.5
```
