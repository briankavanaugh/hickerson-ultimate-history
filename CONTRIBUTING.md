# Contributing

Corrections and additions are welcome: new circulating shows, fixed dates, better programming details, merged duplicates. Hickerson's own wording is kept wherever possible, so changes should be clearly sourced additions or fixes rather than rewrites.

**Not comfortable with Git?** [Open an issue](https://github.com/briankavanaugh/hickerson-ultimate-history/issues/new/choose) and pick a form: *Add or correct show information* or *Add a show that isn't in the book*. Describe the change and its source, and a maintainer will make the edit. Questions go in [Discussions](https://github.com/briankavanaugh/hickerson-ultimate-history/discussions).

## Where things live

| Path | Contents |
|---|---|
| `shows/a.md` … `shows/xyz.md` | The show entries, one file per letter (X, Y and Z share a file) |
| `front-matter/` | Introduction, network history, how to use the book, sources, sponsors, remote locations |
| `appendices/` | Numbered-series lists and episode logs |
| `supplements.md` | Each supplement's introduction and the shows it added |
| `dist/` | The single-file edition. **Generated: don't edit it by hand.** |
| `REVIEW.md` | Open questions left over from the PDF conversion (a good place to start) |
| `tools/` | `combine.py` rebuilds `dist/`; `check_links.py` checks links and anchors |

## How an entry is laid out

```markdown
<a id="show-abbott-and-costello"></a>

## Abbott and Costello

(Musical variety; with Bud Abbott and Lou Costello) (7/3/40...6/9/49) (340 episodes broadcast)

- 7/3/40 – 9/25/40, Sal Hepatica, NBC, Wed, 9 pm (Summer replacement for Fred Allen “Time To Smile”)
- 10/8/42 – 3/18/43; …, Camel, NBC, Thu, 7:30 pm; 10 pm as of 1/7/43
  - 99 shows available; 10/15/42; 11/19/42; … (AC) (TD) (DR) (DS) (JHa)
- Theme – “Camel Jingle” “Time to Smile” (for 1940 series) by Les Brown

> **Supplement 3:**
>
> - 1 more show available; 7/31/40 (JHa)
```

- **Anchor line:** `<a id="show-…">` is what every link points to. Never change or remove an existing anchor. A new show gets `show-` plus its title in lowercase with hyphens, and the id must be unique across the whole book (add `-2`, `-3` … if it's taken).
- **Description:** the paragraph under the title holds the show type, cast and overall dates.
- **Runs:** top-level bullets are broadcast runs (dates, sponsor, network, day, length, time).
- **Availability:** nested bullets are “shows available” lines, logs and remotes. End them with the contributor's source initials in parentheses, such as `(JHa)`, matching the list in `front-matter/sources.md`. Add yourself there if you're a new source.
- **Supplement notes:** quoted blocks labelled with the supplement they came from. Leave these as they are; they record what each supplement said.
- **Links:** a cross-reference links to the target's anchor, such as `(see [Adventures of the Abbotts](#show-adventures-of-the-abbotts-the))`, or `[Name](h.md#show-…)` when the target is in another letter file.

The abbreviations (Bl, Mut, Sus, 5t, 15m and so on) are explained in `front-matter/how-to-use.md`.

## Making a change

1. Fork the repository and edit the files under `shows/`, `front-matter/`, `appendices/` or `supplements.md`.
2. For a new show, put it in alphabetical order in its letter file and add it to the title list at the top of that file.
3. Rebuild the single-file edition and check links (Python 3, no packages needed):

   ```
   python tools/combine.py
   python tools/check_links.py
   ```

4. Commit `dist/` together with your edits and open a pull request. Say where the information came from (a catalog, a log, a Radio Guide listing, a recording you hold).

The pull-request check fails if `dist/` is out of date or a link or anchor is broken.
