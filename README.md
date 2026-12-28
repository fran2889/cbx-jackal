# cbx-jackal

Transcode a CBZ comic archive's JPEG pages to JPEG XL — **losslessly, and with
the original JPEG still byte-for-byte recoverable** — while preserving entry
order and passing through everything else untouched.

```
$ cbx-jackal book.cbz
book.cbz -> book.jxl.cbz
mode: lossless (JPEG bytes recoverable with djxl)
199/200 converted, 1 passed through, 0 not converted
```

Measured on real scanned pages, JPEG pages shrink **19–48%** with zero quality
loss, and `djxl` reproduces the source file exactly:

```
$ djxl page001.jxl recovered.jpg
JPEG XL decoder v0.11.1
Reconstructed to JPEG.
$ sha256sum page001.jpg recovered.jpg
505661c8...  page001.jpg
505661c8...  recovered.jpg
```

## Why this is worth doing

Every tool available for shrinking a comic archive either re-encodes lossily or
leaves the bytes alone. JPEG XL's *lossless transcoding* mode is the first
generation of encoders that gives you smaller **and** lossless **and**
reversible at the same time. That combination is what makes re-encoding worth
doing at all — and it is what nothing exposed as a safe, order-preserving,
one-command operation until now.

Two properties do the work:

- **Lossless by default, with no flag.** libjxl defaults to lossless-transcoding
  for JPEG input, so a bare `cjxl in.jpg out.jxl` is already reversible.
- **Reversibility rides in the container.** libjxl embeds *JPEG bitstream
  reconstruction data*, so `djxl` recovers the original file. This is not the
  same as lossless pixels: JPEG cannot be restored from decoded pixels alone —
  two JPEGs differing only by an inserted 22-byte comment marker decode to
  identical pixels. Only the lossless mode carries the data needed to undo that,
  and only the lossless mode keeps it.

## Installing cjxl

`cjxl` is the single external dependency. It is **never bundled**: two libjxl
copies on one Linux host fight over global decoder handler registration, and the
wrong one can win silently.

### Linux

Your distribution's `libjxl` tools package provides `cjxl`:

```bash
# Debian, Ubuntu
sudo apt install libjxl-tools

# Fedora
sudo dnf install libjxl-tools

# Arch
sudo pacman -S libjxl-tools
```

### macOS

```bash
brew install jpeg-xl
```

Then put Homebrew's `bin` on your `PATH` if it is not already:
`export PATH="$(brew --prefix)/bin:$PATH"`.

### Windows

Download a release build from the
[libjxl releases page](https://github.com/libjxl/libjxl/releases) and put the
extracted `cjxl.exe`, `djxl.exe` and `jxlinfo.exe` on your `PATH`. Alternatively
use whichever package manager you already have — scoop, winget, chocolatey — if
it ships libjxl under a name you can confirm with `cjxl --version` afterwards.

### Verify

```bash
cjxl --version   # JPEG XL encoder v0.11.1
djxl --version
```

## Installing magick

`magick` from ImageMagick 7 is required **only when you use `--max-width` or
`--max-height`**. It is **never bundled** for the same reason `cjxl` is not. The
tool checks for it **before opening any archive**, so a run with a box and no
`magick` fails immediately rather than partway through a book.

### Linux

Your distribution's ImageMagick package provides `magick`:

```bash
# Debian, Ubuntu
sudo apt install imagemagick

# Fedora
sudo dnf install imagemagick

# Arch
sudo pacman -S imagemagick
```

### macOS

```bash
brew install imagemagick
```

Then put Homebrew's `bin` on your `PATH` if it is not already:
`export PATH="$(brew --prefix)/bin:$PATH"`.

### Windows

Download ImageMagick from [imagemagick.org](https://imagemagick.org/) and put
`magick.exe` on your `PATH`. Alternatively use whichever package manager you
already have — scoop, winget, chocolatey — if it ships ImageMagick 7 under a
name you can confirm with `magick --version` afterwards.

### Verify

```bash
magick --version   # ImageMagick 7.x.x
```

**Note on behaviour.** When `--max-width` or `--max-height` is given:

- Pages that already fit the box are left **untouched** — encoded at whatever
  `--quality` says, which means byte-for-byte recoverable unless you asked for
  lossy.
- Oversized pages are shrunk to fit using
  `magick -auto-orient -resize '<W>x<H>>'` into a **JPEG intermediate**, then
  transcoded losslessly with `cjxl`. So the downscaled page is
  **pixels-recoverable, but the source JPEG is not** — the report states this
  per page, and the run is reported as **lossy**, because a resample discards
  pixels no matter what `cjxl` then does.
- A downscaled page's intermediate is written at `--quality N` when given, and
  at 90 otherwise. The quality is spent *there* rather than on the `cjxl` call:
  a resampled page is already lossy, so re-encoding it a second time measures
  both worse and larger than not doing it.
- EXIF orientation is **honoured**: a page's display width is measured after
  rotating it upright, so `--max-width` never constrains a page's height.
- A **double-page spread** (display aspect ≥ 1.35:1) keeps its full width —
  `--max-width` is not applied — but still respects `--max-height`. Spreads are
  recognised, never split.

## Installing 7z

A CB7 or 7Z input also needs the `7z` command from 7-Zip / p7zip. `7z` is
**never bundled**: a system binary is used, and nothing here installs it for
you.

`7z` must be available as `7z`, not `7zz` or `7za`. Systems that ship only `7zz`
(some Linux distributions) or `7za` (the "AES" variant) need a `7z` symlink or
alias pointing to it, because the tool checks for `7z` by that name.

### Linux

Your distribution's p7zip package provides `7z`:

```bash
# Debian, Ubuntu
sudo apt install p7zip-full

# Fedora
sudo dnf install p7zip

# Arch
sudo pacman -S p7zip
```

### macOS

```bash
brew install p7zip
```

Then put Homebrew's `bin` on your `PATH` if it is not already:
`export PATH="$(brew --prefix)/opt/p7zip/bin:$PATH"`.

### Windows

Download 7-Zip from the [7-Zip website](https://www.7-zip.org/) and put `7z.exe`
on your `PATH`. Alternatively use whichever package manager you already have —
scoop, winget, chocolatey — if it ships 7-Zip under a name you can confirm with
`7z` afterwards.

### Verify

```bash
7z --help
```

## Installing unrar

A RAR or CBR input needs the `unrar` command from RARLAB UnRAR. Like `7z`,
`unrar` is **never bundled**: a system binary is used, and nothing here installs
it for you. `unrar` is required for RAR inputs; there is no fallback to `7z`.

### Linux

Your distribution's multiverse or equivalent repository provides `unrar`:

```bash
# Debian, Ubuntu
sudo apt install unrar

# Fedora
sudo dnf install unrar

# Arch
sudo pacman -S unrar
```

### macOS

Build the official command-line tool from source:

```bash
curl -fsSLO https://www.rarlab.com/rar/unrarsrc-7.2.1.tar.gz
tar -xzf unrarsrc-7.2.1.tar.gz
make -C unrar
sudo install -m 755 unrar/unrar /usr/local/bin/unrar
```

### Windows

Download UnRAR from the
[RARLAB download page](https://www.rarlab.com/download.htm) and put `unrar.exe`
on your `PATH`. Alternatively use whichever package manager you already have if
it ships `unrar`.

### Verify

```bash
unrar | head -n 1
```

cbx-jackal checks for `cjxl` **before opening any archive**, so a missing
dependency is reported up front rather than discovered 150 pages into a run:

```
$ cbx-jackal book.cbz
cbx-jackal: missing tools: cjxl

cjxl was not found on PATH.
...
```

## Install

Python 3.14 or newer. No Python dependencies at all — container handling is the
standard library, with no Python imaging libraries. A CB7 or 7Z input also needs
the `7z` command (see [Installing 7z](#installing-7z) above), and a RAR input
needs `unrar` (see [Installing unrar](#installing-unrar) above).

```bash
pip install .
```

Or run it without installing:

```bash
python3 -m cbx_jackal.cli book.cbz
```

## Usage

```
cbx-jackal CBZ|DIR|PATTERN [CBZ|DIR|PATTERN ...] [--recursive] [--quality N] [--format FMT] [--strict] [--dry-run] [--force]
```

| Flag                | Meaning                                                                                                                                                                                                                                                                                 |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--recursive`, `-r` | Descend into subdirectories when a path is a directory.                                                                                                                                                                                                                                 |
| `--quality N`       | Encode lossy at quality 1–100 instead of losslessly. Surrenders byte-for-byte JPEG recovery. 100 and above is lossless. With `--max-width`/`--max-height` the quality is applied to the downscaled page's intermediate instead, and `cjxl` then preserves that intermediate losslessly. |
| `--format FMT`      | Page format of the output; legal values: `jxl`. The output is named `<input>.<format>.cbz` either way, and the container never varies with the input. Default: `jxl`.                                                                                                                   |
| `--strict`          | Write nothing at all if any page fails to convert, instead of copying the failed page through and completing the archive.                                                                                                                                                               |
| `--dry-run`         | Report the plan and the real size figures without writing anything.                                                                                                                                                                                                                     |
| `--force`           | Overwrite an existing `<name>.<format>.cbz`.                                                                                                                                                                                                                                            |

Output is always a **new file** `<input>.<format>.cbz` beside the input, where
`<format>` is what `--format` names. Never in-place, never without `--force`.
The input archive is never modified.

### Converting a whole directory, or a pattern

Point the tool at a folder instead of globbing by hand:

```
$ cbx-jackal ~/comics/2024
~/comics/2024/issue-01.cbz -> ~/comics/2024/issue-01.jxl.cbz
mode: lossless (JPEG bytes recoverable with djxl)
24/24 converted, 1 passed through, 0 not converted
```

A wildcard pattern works too. **Quote it**, so the shell hands it over whole
instead of expanding it first — an unquoted `lib/*.cbz` arrives as a list of
files, which converts just the same, but the tool cannot then tell you the
pattern matched nothing:

```
$ cbx-jackal "$HOME/comics/2024/issue-0*.cbz"
```

Quoting stops the shell from expanding `*`, but it also stops it expanding `~`,
so use `$HOME` (or an absolute path) rather than `~/comics/...` inside a quoted
pattern.

|                        | Behaviour                                                                                                                                                   |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Scanned**            | `.cbz`, `.zip`, `.cb7`, `.7z`, `.rar`, any case. Nothing else — `notes.txt` beside the books is ignored, not reported as unreadable.                        |
| **Not descended into** | Subdirectories, unless `--recursive` is given. A pattern is never recursive: `**` behaves as `*`.                                                           |
| **Where output lands** | Beside each input, mirroring the tree. `lib/a/book.cbz` → `lib/a/book.jxl.cbz`; nothing is hoisted or flattened.                                            |
| **Output name**        | Always `<stem>.<format>.cbz`, where `<format>` is what `--format` names. `book.zip` yields `book.jxl.cbz`, never `book.jxl.zip`.                            |
| **Already converted**  | `<stem>.<format>.cbz` files, for every declared format, are skipped, so rescanning a directory does not produce `a.jxl.jxl.cbz`.                            |
| **Symlinks**           | Not followed when *found by a scan*. A symlink you name yourself is followed, because you named it.                                                         |
| **Order**              | Sorted, each directory's own entries, depth-first, and pattern matches sorted too. Two runs over the same tree process the same archives in the same order. |
| **Named twice**        | Converted once. `cbx-jackal lib lib/a.cbz` gives one report block, in the order first reached.                                                              |
| **Nothing matched**    | One note naming the directory or pattern, exit code `0`.                                                                                                    |

Paths are reported exactly as you typed them, not absolutised.

A subdirectory that cannot be read is skipped with a warning and the rest of the
tree is still converted. The converter, the exit-code contract, and one report
block per archive are all unchanged — a scan is just a longer list of paths, so
a bad archive in the middle still does not abandon the batch.

### Exit codes

| Code | Meaning                                                                                                                              |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `0`  | Every JPEG page converted. Pass-through entries never affect this.                                                                   |
| `1`  | At least one JPEG page failed to convert, or an archive was unreadable.                                                              |
| `2`  | Usage error, a missing tool (`cjxl` always, `7z` or `unrar` when an input needs it), or the output already exists without `--force`. |

## Container-specific behaviour

| Container                    | Behaviour                                                                                                                                       |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| **CBZ, ZIP**                 | Standard library only. No external tools.                                                                                                       |
| **CB7, 7Z, RAR**             | Uses `7z` for CB7/7Z and `unrar` for RAR; output is always CBZ.                                                                                 |
| **Solid archives (7Z, CB7)** | Every entry is stored byte-exact, but the internal container layout is **not preserved** — re-inserting one member re-deflates the whole block. |
| **Encrypted archives**       | Refused with a message naming the archive as encrypted; exit code 1; **every other input in the run still converts**.                           |

## What happens to each entry

Every entry gets exactly one outcome, in the source's **stored order**. Nothing
is sorted, renumbered, or repaired.

| Entry                                                  | Action                                | Output name            |
| ------------------------------------------------------ | ------------------------------------- | ---------------------- |
| `.jpg` / `.jpeg`, any case, converts cleanly           | transcode                             | `<stem>.jxl`           |
| `.jpg` / `.jpeg` that `cjxl` rejects                   | copied verbatim, **not dropped**      | **original name kept** |
| Extension says `.jpg`, content is another image format | transcode (`cjxl` sniffs content)     | `<stem>.jxl`           |
| Already `.jxl`                                         | copied verbatim, **never re-encoded** | unchanged              |
| `ComicInfo.xml`, `readme.txt`, any non-image           | copied verbatim                       | unchanged              |
| `__MACOSX/` and resource-fork junk                     | copied verbatim                       | unchanged              |
| Nested folders                                         | copied verbatim, structure preserved  | unchanged              |
| Anything unreadable from the source                    | abort that input, leave no output     | —                      |

Three reporting classes, because conflating the second and third would make a
healthy run look broken:

| Class             | Meaning                                            | Affects exit code |
| ----------------- | -------------------------------------------------- | ----------------- |
| converted         | JPEG page successfully transcoded                  | no                |
| passed through    | non-JPEG entry, or one deliberately not transcoded | no                |
| **not converted** | a JPEG entry left as-is because `cjxl` failed      | **yes**           |

```
199/200 converted, 1 passed through, 1 not converted
page014.jpg: Error while decoding the JPEG image. It may be corrupt (e.g. truncated) ...
```

### Design decisions worth stating

- **A failed page leaves a hole, never a misnumbering.** Because nothing is
  renumbered, a page that fails and is copied through stays at its original
  index under its original name. The book gets a visible hole instead of a book
  whose page 15 is suddenly the old page 16.
- **An existing `.jxl` is never re-encoded.** Round-tripping it through the
  transcoder strips the JPEG bitstream reconstruction data — the one way to
  silently destroy reversibility.
- **`ComicInfo.xml` is never rewritten.** The entry count never changes, so
  `<Pages Count>` stays correct untouched.
- **Everything is written `ZIP_STORED`.** JXL is already entropy-coded, so
  deflate measured under 1% gain while costing real CPU on every page.
- **Output is atomic.** Built to a temp file in the destination directory,
  `fsync`'d, then `os.replace`d. A failed run leaves no output file, never a
  partial one.

## Troubleshooting

libjxl sets `lossless_jpeg=1` by default for JPEG input, so passing only a
quality flag fails outright:

```bash
cjxl in.jpg out.jxl                                             # lossless, reversible
cjxl --quality=90 in.jpg out.jxl                                # exit 1, no output
cjxl --quality=90 --lossless_jpeg=0 in.jpg out.jxl              # lossy, irreversible
```

```
Must not set quality below 100 in combination with --lossless_jpeg=1,
which is set by default.
```

Every lossy invocation must pass `--lossless_jpeg=0` as well. cbx-jackal does
this for you, which is why `--quality 90` works at all.

## Tests

The suite uses stdlib `unittest`, matching the zero-dependency stance the
project takes at runtime. `djxl` round-trip assertions are skipped if `djxl` is
absent; everything else skips if `cjxl` is absent.

Development tools are pinned in `uv.lock` and installed as optional extras:

```bash
uv sync --all-extras --locked
make test
```

`make check` runs formatting, Ruff, YAML linting, docstring coverage, type
checking, and tests. `make check-full` adds the repository checks, dependency
audit, wheel smoke test, and coverage. `make format` applies the formatters.
`make hooks` installs the pre-commit git hooks for this checkout.

On Linux arm64, `taplo` has no wheel and is skipped by `uv sync`. Install it
separately (for example `cargo install taplo-cli --locked`) and run
`TAPLO=taplo make check` so the TOML format check is included.

Set `PYTEST_ARGS` to add pytest arguments, for example
`make test PYTEST_ARGS=-x`. The suite runs serially because some tests inspect
the shared temporary directory.

## Releases

release-please turns Conventional Commit pull request titles into a draft
release and version bump. The release workflow builds the sdist and wheel,
checks them with Twine, smoke-tests the wheel, and attaches both to the release.
Publishing to PyPI is a manual workflow run against a published tag, using
trusted publishing through the protected `pypi` environment; see
[docs/PYPI_PUBLISHING.md](docs/PYPI_PUBLISHING.md) for the runbook.

## Commit messages

[Conventional Commits](https://www.conventionalcommits.org/): a lowercase type,
then the subject. The body carries the reasoning, and it should — the history is
where the *why* of this codebase lives.

```
fix: treat output-name collisions the way readers resolve them

Compare via NFC normalisation plus casefold, matching how ZIP readers on
macOS and Windows resolve member names.
```

Types: `feat`, `fix`, `chore`, `refactor`, `docs`, `test`, `perf`, `build`,
`ci`, `style`, `revert`. A scope is optional: `feat(cli): add --dry-run`.

The local `gitlint` hook also accepts `feature` and `bugfix`, which is what
`bmad-build` emits from a plan's `type` frontmatter. PR titles must use the
canonical types instead — `feat` for a feature and `fix` for a bug fix — because
release-please derives version bumps only from those types.

### Enabling the checks

`make hooks` installs the [`pre-commit`](https://pre-commit.com) hooks declared
in `.pre-commit-config.yaml`:

- `pre-commit` runs `ruff check --fix`, `docformatter`, and `ruff format` on
  staged Python files. A hook that rewrites a file aborts the commit; re-stage
  and commit again.
- `commit-msg` runs `gitlint` with the checked-in `.gitlint` configuration and
  enforces the Conventional Commits rules above.
- `pre-push` runs `make type-check test check-docs docstring-check`.

`pre-commit` refuses to install while a `core.hooksPath` is set. A checkout that
used the previous custom `.githooks` hook has a local one pointing at the
deleted directory; clear it once with
`git config --local --unset-all core.hooksPath` before installing. The hooks do
not change your global Git configuration. `--no-verify` bypasses them for a
single commit, and `SKIP=ruff-check git commit` skips one hook.

## Requirements and non-goals

- **Reader compatibility.** Output is JXL-only and will not display in most
  comic readers. Chosen knowingly after weighing the sidecar alternative, and
  made acceptable by byte-level reversibility.
- **Long-term archival preservation.** JXL decoder support outside a few
  libraries is too thin to recommend as a retention format. This tool's case is
  per-user size and reversibility, not durability over decades.
- **DPI preservation.** Pixel dimensions survive; physical density does not, and
  is knowingly dropped.
- **No image manipulation beyond bounded downscaling.** No rotate, crop, colour
  change, or `ComicInfo.xml` rewriting. Resize is supported via `--max-width`
  and `--max-height` for downscaling oversized pages only; pages that already
  fit the box are untouched, spreads are never split.
- **No page-order repair.** Readers own the sort. This tool never silently
  reorders a book.

## License

GPL-3.0-only — see `LICENSE`. Each Python file carries
`SPDX-License-Identifier: GPL-3.0-only`.
