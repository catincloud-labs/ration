# Changelog

**Not a release log.** The releases are the signed `v*` tags and their GitHub
releases (README, *Versions and releases*). This file holds what this
repository's documents used to say, moved here when each sentence was found
dead and rewritten (`AGENTS.md`, *Repo conventions*). A reader carrying an old
claim finds it here, labelled dead, rather than finding nothing. Two sections,
*Installing, and the first upload's own page* and, under
`docs/design/coordination-substrate.md`, *The review stamp, and the command
that reads from it*, hold sentences moved while still true, and each says why.

**FROZEN, entry by entry: read every date below as "true when written".**
Nothing in this file is current. Each entry quotes the dead text, says when it
was read dead and against what, and names the commit its wording entered with,
from `git log --reverse -S"<phrase>" -- <file>`. Dates are UTC.

## README.md

### Versions and releases

- **`**No release has been cut**: install from a checkout, as below.`** The
  section's first sentence, in this wording from `6b96854`
  (2026-11-01T00:58:19Z); the phrase "No release has been cut" stood there
  from `9ada7a1` (2026-10-29T00:51:42Z), the commit that published the tree. Read dead 2026-11-01 against the signed
  tag `v0.1.0` (tag object `6183190`, naming commit `a386571`) and its GitHub
  release, <https://github.com/catincloud-labs/ration/releases/tag/v0.1.0>,
  published 2026-11-01T01:34:28Z by the run
  <https://github.com/catincloud-labs/ration/actions/runs/41261517505>, which
  verified the tag's signature and passed the suite at `a386571`. The sentence
  now directs a reader to the releases and to a clone at a release's tag.

### The first piece of work, and why it is not the service

- **`The contract requires a conflict to be reported *without writing*, which
  holds, and says nothing about the version it carries.`** The second
  sentence of the paragraph headed "Not a contract defect", in this wording
  from `9ada7a1` (2026-10-29T00:51:42Z), the commit that published the tree.
  Read dead 2026-11-09 against `tests/conformance/test_compare_and_set.py` as
  this entry's commit leaves it: the test requires a conflict's version to be
  one the key has held, as `Conflict` in `src/ration/contract.py` states it.
  Before that commit the test required the key's current version, so the
  sentence understated what the suite decided either way. The sentence now
  says the contract asks only that the key has held the version, and names
  the test that decides it.

### Versions and releases, on what the wheel carries

- **"This package is not published to a registry: the wheel would carry
  `src/ration` and not the suite that judges it, and the suite is the
  point."** The third sentence of the paragraph headed "Do not install by the
  bare name", in this wording from `9ada7a1` (2026-10-29T00:51:42Z), the
  commit that published the tree. Read dead 2026-11-09 against the tree this
  entry's commit leaves, where the conformance suite, its violators and its
  support modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The wheel now carries the suite. The paragraph still
  says the package is not published to a registry, which stays true, and now
  says the wheel carries the suite as `ration.conformance`, with pytest as its
  `conformance` extra.

### Versions and releases, once a release is uploaded

- **`A release carries no files of its own.`** The first sentence of the
  section's third paragraph, from `58aa81c` (2026-11-01T01:46:40Z). Read dead
  2026-11-10 against the tree this entry's commit leaves, where a signed `v*`
  tag starts `.github/workflows/publish.yml`, which calls
  `.github/workflows/release.yml` for the tag checks and the suite, uploads
  the distribution to PyPI as `catincloud-ration` from `v0.2.1` on, and then
  creates the GitHub release; `release.yml` no longer starts on a tag (#24). A
  release from `v0.2.1` on has files on PyPI, so the sentence now says a
  GitHub release carries no files of its own.
- **"A release is a signed `v*` tag and the GitHub release
  `.github/workflows/release.yml` creates from it, after verifying the tag's
  SSH signature against `.github/allowed_signers`, reading the tag's name as
  exactly `v` and the version `pyproject.toml` carries at the tagged commit,
  and running the suite there."** The same paragraph's third sentence, in this
  wording from `c61460e` (2026-11-01T01:47:23Z); its first clause stood there
  from `58aa81c` (2026-11-01T01:46:40Z). Read dead 2026-11-10 against the tree
  this entry's commit leaves, where a signed `v*` tag starts
  `.github/workflows/publish.yml`, which calls `.github/workflows/release.yml`
  for the tag checks and the suite, uploads the distribution to PyPI as
  `catincloud-ration` from `v0.2.1` on, and then creates the GitHub release;
  `release.yml` no longer starts on a tag (#24). The sentence now says
  `publish.yml` makes the upload and the GitHub release, after `release.yml`,
  which it calls, has run the same checks.
- **`This package is not published to a registry.`** The second sentence of
  the paragraph headed "Do not install by the bare name", in this wording from
  `f99e485` (2026-11-09T20:52:08Z). Read dead 2026-11-10 against the tree this
  entry's commit leaves, where a signed `v*` tag starts
  `.github/workflows/publish.yml`, which calls `.github/workflows/release.yml`
  for the tag checks and the suite, uploads the distribution to PyPI as
  `catincloud-ration` from `v0.2.1` on, and then creates the GitHub release;
  `release.yml` no longer starts on a tag (#24). The sentence was true of
  every release when written. Against this tree, it denies a release path the
  tree now has, and it would be false of the first release that path uploads.
  The sentence now says no release is on PyPI yet and that `v0.2.1` is the
  first to be uploaded, as `catincloud-ration`, and points to the new
  *Installing* section; that sentence dies when `v0.2.1` is uploaded.

### Installing, and the first upload's own page

Each of the three sentences below was true when it was moved. Whatever README
the `v0.2.1` tag carries becomes the description PyPI shows for `0.2.1`, and an
uploaded version's description is never replaced. The first two would have
been false on that page from the moment it was published. The third would have
read there as a condition the page itself had already met. So all three were
rewritten on 2026-11-10, before that tag, to state the release path, which is
true before the upload and after it. Each was read against the `0.2.1`
description the README at this entry's commit would become.

- **"No release is on PyPI yet. The first that
  `.github/workflows/publish.yml` uploads is `v0.2.1`; until then, install from
  a clone at a release's tag, as under *Versions and releases*. From that upload
  on:"** The second to fourth sentences of *Installing*, from `239f95a`
  (2026-11-10T00:41:31Z). They now say `publish.yml` uploads each release to
  PyPI from `v0.2.1` on, and that an earlier release installs from a clone at
  its tag.
- **"No release of this package is on PyPI yet; the first to be uploaded, as
  `catincloud-ration`, is `v0.2.1` (*Installing*, above)."** The second
  sentence of the paragraph headed "Do not install by the bare name", under
  *Versions and releases*, from `239f95a` (2026-11-10T00:41:31Z). It now says
  `publish.yml` uploads this package's releases to PyPI as `catincloud-ration`
  from `v0.2.1` on.
- **"Once `v0.2.1` is uploaded, the same package and extra install from PyPI,
  with `pip install "catincloud-ration[conformance]"`."** The sentence under
  *Running the suite against your own store* that follows the install from a
  clone. Its opening clause, "Once `v0.2.1` is uploaded", is from `239f95a`
  (2026-11-10T00:41:31Z). The rest stood there from `ca2c397`
  (2026-11-10T00:26:22Z), which wrote it as "From `v0.2.1` on, ...". The
  sentence now reads as `ca2c397` wrote it.

### Paths to the suite

- **Every `tests/conformance/`, `tests/support/backends.py`,
  `tests/support/codecs.py`, `tests/violators.py`, `tests/frame_violators.py`
  and `tests/permitted.py` in the README, and the one `tests/conformance/` in
  `SECURITY.md`.** Fifteen lines, where the dead text is the path and the
  sentence around it stands. The lines entered with `9ada7a1`
  (2026-10-29T00:51:42Z), `ad14ac6` (2026-10-30T18:28:26Z), `7a2af57`
  (2026-11-09T15:56:32Z), `5f10f67` (2026-11-09T16:19:23Z) and `e0604ee`
  (2026-11-09T19:00:29Z); `git log --reverse -S"<line>" df5d884e -- README.md`
  names the one for each line. Read dead 2026-11-09 against the tree this
  entry's commit leaves, where the conformance suite, its violators and its
  support modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). Each path now reads as it moved:
  `tests/conformance/` as `src/ration/conformance/`,
  `tests/support/<module>.py` as `src/ration/conformance/support/<module>.py`,
  and `tests/<module>.py` as `src/ration/conformance/<module>.py`.

### The frame, and the suite of frames built wrong on purpose

- **"The frame inside is an unchanged v1 frame, and its seven checks run on
  its bytes as they would on a body's"** and **"the order in which
  `src/ration/frame.py` runs its seven checks"**. The first from `bdc73ff`
  (2026-10-30T18:13:39Z), the second from `7a2af57` (2026-11-09T15:56:32Z).
  Read dead 2026-11-21 against the tree this entry's commit leaves, where
  `src/ration/frame.py` states a maximum of 1 MiB of body, refuses past it as
  `oversized`, the tenth control, as its third check of eight, and refuses a
  text longer than the largest frame's as `oversized` before it reads a
  character (#36). Both now say eight.
- **"a frame has exactly one text, the one `encode_text` writes, and any other
  string is refused as `malformed-text`, the ninth control, before any frame
  check runs."** From `bdc73ff` (2026-10-30T18:13:39Z). Read dead 2026-11-21
  against the tree this entry's commit leaves, where `src/ration/frame.py`
  states a maximum of 1 MiB of body, refuses past it as `oversized`, the tenth
  control, as its third check of eight, and refuses a text longer than the
  largest frame's as `oversized` before it reads a character (#36). The
  sentence now names the longest text, 1,398,126 characters, says a longer
  string is refused as `oversized` and any other as `malformed-text`, and that
  both come before any frame check.

### A refusal that arrives late

- **"And every one of its tests runs against four stores built wrong on
  purpose"**, in the bullets under *A refusal that arrives late*, from
  `9ada7a1` (2026-10-29T00:51:42Z). Read dead 2026-11-23 against the tree this
  entry's commit leaves, where the test sweep removed the cases both of its
  readers and its plant passes showed another kept case covers (#35). Each
  test of `tests/test_postgres_killed_connection.py` now runs the correct
  store and the stores that break its rule, and the bullet says so.

## AGENTS.md

### Merging, the cold review and the record

- **`A pull request body may be corrected in place, with a visible dated note
  saying what changed.`** The second sentence of the bullet on correcting a
  posted claim, in the subsection the organisation's repositories keep
  byte-identical. It stood there from `9ada7a1` (2026-10-29T00:51:42Z), the
  commit that published the tree. Read dead 2026-11-04 against the owner's
  ruling of that day: a draft pull request's body is edited freely, with no
  note of what changed, and the visible dated note applies once a pull
  request has left draft. The sentence now says so.

- **`It does not merge, deploy or widen a token's reach without the owner's
  word in that session.`** The second sentence of *A session opens the pull
  request and stops*, in the subsection the organisation's repositories keep
  byte-identical. It stood there from `9ada7a1` (2026-10-29T00:51:42Z), the
  commit that published the tree. Read dead 2026-12-02 against the owner's
  ruling that a merge is never a session's act: every session now acts as
  the organisation's own GitHub App, whose merge GitHub refuses, and the
  owner runs the merge from a login no session holds. The bullet now says
  so.
- **``Leaving draft removes the last lock GitHub enforces against an
  `--admin` merge of a green pull request, so after it the guard is the
  owner's word to merge and the permission layer.``** The last sentence of
  *A pull request leaves draft when its code is ready*, in the same
  subsection. It stood there from `9ada7a1` (2026-10-29T00:51:42Z). Read
  dead 2026-12-02 against the same ruling: GitHub refuses a session's merge
  whether or not the pull request is a draft. The sentence now says the
  draft flag is the last lock against the owner's merge, and that a session
  cannot merge in either state.

- **`Rules for a session's own pull requests. The owner ruled the stop, who
  runs the merge and its method, the commit trailer, the default against
  closing, the cold review, when a pull request leaves draft, the
  issue-correction rule and a value's one home; the rest is practice sessions
  learned, mostly from corrected posts.`** The first two sentences of the
  subsection's lead, in the subsection the organisation's repositories keep
  byte-identical. The first stood there from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree, and the second
  in this wording from `b274a27` (2026-11-26T03:54:21Z). Read dead 2026-12-15
  against the owner's ruling of 2026-12-15 on what a session cleans up after
  its work: the subsection now holds that rule, which the first sentence left
  out and the second called practice. The two sentences now name it.

### The README describes; the suite decides

- **"The contract is stated in `src/ration/contract.py` and decided by
  `tests/conformance/`."** The section's first sentence, in this wording from
  `9ada7a1` (2026-10-29T00:51:42Z), the commit that published the tree. Read
  dead 2026-11-09 against the tree this entry's commit leaves, where the
  conformance suite, its violators and its support modules are the package
  `ration.conformance`, under `src/ration/conformance/`, and this repository's
  registry of stores is `tests/cases.py` (#20). The sentence now names the
  suite the package ships, `src/ration/conformance/`.

### What the closing keywords job reads

- **"Guarded, not merely written down: the `closing keywords` job runs the
  guard over the PR body, every commit message and GitHub's own
  `closingIssuesReferences`."** The first sentence of the bullet under the
  closing-verb rule in *Change workflow*, in this wording from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-11-14 against `.github/workflows/checks.yml` as this entry's commit
  leaves it, where the job also scans the pull request title, in a step of
  its own between the body scan and the commit scan. The sentence now names
  the title, and the next one says why a close there is refused even when
  meant.

### Enabling the hook on a clone that already sets a hooks directory

- **"Enable the hook per clone - it does not install itself:
  `git config core.hooksPath .githooks`."** The last sentence of the bullet
  under the closing-verb rule in *Change workflow*, in this wording from
  `9ada7a1` (2026-10-29T00:51:42Z), the commit that published the tree, and
  re-wrapped unchanged in `922eb96` (2026-11-14T02:37:30Z). Read dead 2026-11-22 against `git config` itself: the
  command sets the clone's local value with no warning, replacing a local
  one and overriding a global one, so on a clone that already pointed
  `core.hooksPath` at another hooks directory, following the sentence as
  written stopped every other hook that directory ran there. The sentence
  now keeps a value `git config --get core.hooksPath` prints, has that
  directory run `.githooks/commit-msg`, and sets `.githooks` only when no
  value is set.

### Every CI check runs from this tree

- **"`.github/workflows/checks.yml`, `pr-hygiene.yml` and `release.yml` are
  local jobs."** The second sentence of the bullet headed "Every CI check runs
  from this tree", under *Repo conventions*, in this wording from `3808200`
  (2026-11-01T01:17:06Z). Read dead 2026-11-10 against the tree this entry's
  commit leaves, where `.github/workflows/publish.yml` runs on every pull
  request and on a signed `v*` tag, from this tree like the other three (#24).
  The sentence now names all four.
- **"Rename one and the gate goes quiet rather than red."** The bullet on the
  required job names, under *Repo conventions*, from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-11-28 against the `main` branch's rules,
  `gh api repos/catincloud-labs/ration/rules/branches/main`, whose required
  status checks are `markdown` and `closing keywords` (organisation ruleset
  20265561), `power of ten` (27802318), `pr-hygiene` (21754461) and `tests`
  (20301271), each with no bypass actor: a required context that never
  reports never passes, so a pull request waits on it rather than merging.
  The bullet now says a rename leaves every pull request waiting, adds
  `power of ten` to the names it lists, and says a rename edits the
  organisation ruleset that requires the job, in step with it.

### Deliberately absent

- **"A backend is added to `CASES` in `tests/support/backends.py` and runs
  what is already there."** The second sentence of the bullet headed "No
  fixture that makes a backend pass", in this wording from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). `CASES` is now this repository's list in
  `tests/cases.py`, and the sentence names it there.

### The coding standard, at the checker that reads rules 3 and 5

- **"`tests/` and `scripts/` are class C at ceiling 15"** and the list before
  it, **"cyclomatic ceiling 10, strict typing, no recursion, no `while True`,
  no `global`, no blind `except`"**, in the bullet headed *The coding standard
  is read at class A for `src`*. The list and the words "`tests/` and" are
  from `9ada7a1` (2026-10-29T00:51:42Z), the commit that published the tree;
  "`scripts/` are class C at ceiling 15" is in this wording from `f99e485`
  (2026-11-09T20:52:08Z), read with `git blame`. Read dead 2026-11-21 against
  the tree this entry's commit leaves, where the vendored checker is re-copied
  at the shared source's version that adds a statement ceiling, the own-suite
  readers of rules 3 and 5, and per-class rule 9, and
  `.github/workflows/checks.yml` declares `scripts` class B (#36). The bullet
  now gives class A's statement ceiling and new rules, says the vendored
  guards are class B and their self-tests class C, and names
  `power-of-ten.json` and the checks it declares.

### The pull request title, in a squash

- **"A PR title becomes the merge commit history cites as `#N`"** The first
  clause of the third sentence of the bullet headed "A title is a git
  artifact", under *Change workflow*, in this wording from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-11-24 against `main` at `4e7b198` and this repository's merge
  settings, read with `gh api repos/catincloud-labs/ration`:
  `allow_merge_commit` is false, `squash_merge_commit_title` is `PR_TITLE`
  and `squash_merge_commit_message` is `PR_BODY`. Every pull request merges
  as a squash, whose subject is the title with `(#N)` appended and whose
  message continues with the pull request body, so no merge commit carries a
  title. The clause now says the title becomes the squash commit's subject,
  which history cites as `#N`; the rest of the sentence stands.
- **"A title becomes the merge commit's message"** The opening of the second
  sentence of the sub-bullet beginning "Guarded, not merely written down",
  under the closing-verb rule in *Change workflow*, in this wording from
  `922eb96` (2026-11-14T02:37:30Z). Read dead 2026-11-24 against the same
  commit and settings: the title is the squash commit's subject, and a
  trailer in the body lands on `main` while the title still holds none. The
  sentence now says the title becomes the squash commit's subject; that it
  holds no trailer, and that a close you mean goes in the body, stands.

### Repo conventions, the tool-specific configuration bullet

- **"so this file reaches a tool that does not read it by name."** The end
  of the sentence on `CLAUDE.md` in the bullet headed "No tool-specific
  configuration is tracked", in this wording from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-12-02 against Claude Code's memory documentation,
  <https://code.claude.com/docs/en/memory>:
  Claude Code reads `AGENTS.md` by itself, by default only while no `CLAUDE.md`,
  `.claude/CLAUDE.md` or `CLAUDE.local.md` other than the user's own
  `~/.claude/CLAUDE.md` sits in the working directory or above it. The clause now says the import
  reaches a Claude Code session started at the root, whatever
  `CLAUDE.md`-family files sit on its path.
- **"as only an `@AGENTS.md` import and one sentence pointing at
  `AGENTS.md`"** The middle of the same sentence, in this wording from
  `b7fb15a` (2026-12-01T17:03:33Z); the phrase "as only an `@AGENTS.md`
  import" stood there from `8397090` (2026-11-30T18:32:26Z). Read dead
  2026-12-02 against `CLAUDE.md` as this entry's commit leaves it, and as it
  stood at both of those commits: before the import, the file holds two
  paragraphs, on why it exists and on the import not being a copy. The
  sentence now names all three parts.

## CLAUDE.md

### Why this file exists

- **"This file exists because Claude Code loads `CLAUDE.md` automatically
  and does not load `AGENTS.md` - so without it, the rules that govern this
  repo would sit in a file nothing reads."** The second sentence of the
  file's first paragraph, in this wording from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-12-02 against Claude Code's memory documentation,
  <https://code.claude.com/docs/en/memory>:
  Claude Code reads `AGENTS.md` by itself, by default only while no `CLAUDE.md`,
  `.claude/CLAUDE.md` or `CLAUDE.local.md` other than the user's own
  `~/.claude/CLAUDE.md` sits in the working directory or above it. The paragraph now says so,
  and says the import stays because one such file anywhere on a session's
  path would otherwise turn the rules off.

## .githooks/commit-msg

### The header

- **"Enable per clone (hooks are not tracked into .git/hooks by git):
  `git config core.hooksPath .githooks`"** and, after it, **"a clone that
  has not run the command above has no guard at all."** The header's
  enabling instruction and the end of its next sentence, from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-11-22 for the reason in the AGENTS.md entry *Enabling the hook on a
  clone that already sets a hooks directory*: the command replaces a hooks
  directory the clone already set, and a clone that keeps one that runs this
  file has the guard without having run it. The header now keeps a value
  `git config --get core.hooksPath` prints and has that directory run this
  file, sets `.githooks` only otherwise, and says a clone whose hooks
  directory does not run the hook has no guard.

## .github/workflows/release.yml

### The header

- **"Nothing is built or pushed to a registry: the wheel would carry
  `src/ration` and not the suite that judges it (README, "Versions and
  releases")."** The header's third sentence, in this wording from `c65667b`
  (2026-11-01T02:13:19Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The sentence now says nothing is built or pushed to
  a registry and that a release carries no files of its own, which the
  README's *Versions and releases* states, and gives no reason about the
  wheel.
- **`The release path for this repository, and the only one.`** The header's
  first sentence, from `6b96854` (2026-11-01T00:58:19Z). Read dead 2026-11-10
  against the tree this entry's commit leaves, where a signed `v*` tag starts
  `.github/workflows/publish.yml`, which calls `.github/workflows/release.yml`
  for the tag checks and the suite, uploads the distribution to PyPI as
  `catincloud-ration` from `v0.2.1` on, and then creates the GitHub release;
  `release.yml` no longer starts on a tag (#24). The sentence is now
  `publish.yml`'s, and this header says the file holds the checks that gate a
  release.
- **"A release here is a GitHub release on a signed `v*` tag, created only
  after the tag's SSH signature has been verified against
  `.github/allowed_signers`, the tag's name has been read as `v` and the
  version `pyproject.toml` carries at the tagged commit, and the suite has
  passed there."** The header's second sentence, in this wording from
  `c61460e` (2026-11-01T01:47:23Z); its first clause stood there from
  `6b96854` (2026-11-01T00:58:19Z). Read dead 2026-11-10 against the tree this
  entry's commit leaves, where a signed `v*` tag starts
  `.github/workflows/publish.yml`, which calls `.github/workflows/release.yml`
  for the tag checks and the suite, uploads the distribution to PyPI as
  `catincloud-ration` from `v0.2.1` on, and then creates the GitHub release;
  `release.yml` no longer starts on a tag (#24). The header now names the same
  checks as this file's, and says `publish.yml` calls it as its `gate` job and
  uploads and creates the GitHub release only after they pass.
- **"Nothing is built or pushed to a registry, and a release carries no files
  of its own (README, "Versions and releases")."** The header's third
  sentence, in this wording from `f99e485` (2026-11-09T20:52:08Z), which
  replaced the one in the entry above. Read dead 2026-11-10 against the tree
  this entry's commit leaves, where a signed `v*` tag starts
  `.github/workflows/publish.yml`, which calls `.github/workflows/release.yml`
  for the tag checks and the suite, uploads the distribution to PyPI as
  `catincloud-ration` from `v0.2.1` on, and then creates the GitHub release;
  `release.yml` no longer starts on a tag (#24). The header now says this file
  builds nothing and pushes nothing to a registry, and that the GitHub release
  carries no files of its own.

## .github/workflows/pr-hygiene.yml

### The job id

- **"a rename does not fail -- the check simply never reports, and a check
  that never reports never blocks a merge."** The header comment on the
  `pr-hygiene` job id, from `9ada7a1` (2026-10-29T00:51:42Z), the commit that
  published the tree. Read dead 2026-11-28 against the `main` branch's rules,
  `gh api repos/catincloud-labs/ration/rules/branches/main`, which require
  `pr-hygiene` through organisation ruleset 21754461, with no bypass actor: a
  required context that never reports never passes, so a pull request waits
  on it rather than merging. The comment now says a rename leaves every pull
  request waiting, and that a rename edits the organisation ruleset that
  requires the job, in step with it.

## .github/workflows/checks.yml

### The required job names

- **"A rename does not fail -- the check simply never reports, and a check
  that never reports never blocks a merge. The gate goes quiet rather than
  red."** The comment above the jobs, from `9ada7a1` (2026-10-29T00:51:42Z),
  the commit that published the tree. Read dead 2026-11-28 against the `main`
  branch's rules, `gh api repos/catincloud-labs/ration/rules/branches/main`,
  whose required status checks are `markdown` and `closing keywords`
  (organisation ruleset 20265561), `power of ten` (27802318), `pr-hygiene`
  (21754461) and `tests` (20301271), each with no bypass actor: a required
  context that never reports never passes, so a pull request waits on it
  rather than merging. The comment now says a rename leaves every pull request
  waiting, names `power of ten` among the required jobs, and says a rename
  edits the organisation ruleset that requires it, in step with the rename.

### The power of ten job

- **"`tests/` and `scripts/` are class C at ceiling 15 without being named."**
  The comment above the `power-of-ten` job, from `9ada7a1`
  (2026-10-29T00:51:42Z), the commit that published the tree. Read dead
  2026-11-21 against the tree this entry's commit leaves, where the vendored
  checker is re-copied at the shared source's version that adds a statement
  ceiling, the own-suite readers of rules 3 and 5, and per-class rule 9, and
  `.github/workflows/checks.yml` declares `scripts` class B (#36). The comment
  now says the vendored copies are class B, gives class A's statement ceiling
  and new rules, and names `power-of-ten.json`.

## .github/allowed_signers

### The header

- **".github/workflows/release.yml verifies every pushed v* tag against this
  file, through .github/release/verify-tag.sh, and creates no release for a
  tag it cannot verify."** The header's second paragraph's first sentence,
  from `6b96854` (2026-11-01T00:58:19Z). Read dead 2026-11-10 against the tree
  this entry's commit leaves, where a signed `v*` tag starts
  `.github/workflows/publish.yml`, which calls `.github/workflows/release.yml`
  for the tag checks and the suite, uploads the distribution to PyPI as
  `catincloud-ration` from `v0.2.1` on, and then creates the GitHub release;
  `release.yml` no longer starts on a tag (#24). The sentence now says
  `publish.yml` has each tag verified by `release.yml` and uploads nothing and
  creates no release for a tag that is not verified, and the next sentence
  names `release.yml` rather than "The same workflow"; found by the cold
  review of this entry's pull request.

## .github/PULL_REQUEST_TEMPLATE.md

### The comment on closing keywords

- **"It becomes the merge commit's message"** The opening of the second
  sentence of the comment's last paragraph, which begins "The title is
  scanned too", in this wording from `922eb96` (2026-11-14T02:37:30Z). Read
  dead 2026-11-24 against `main` at `4e7b198` and this repository's merge
  settings, for the reason in the AGENTS.md entry *The pull request title,
  in a squash*. The sentence now says the title becomes the squash
  commit's subject; that it holds no trailer stands.

## docs/design/coordination-substrate.md

### The frame's guarantees, at import

- **"`tests/test_frame.py::test_a_maximum_past_the_length_field_is_refused_at_import`"**,
  the citation in the frame table's row for a maximum that does not fit the
  four-byte length field, from `6f5e822` (2026-11-21T18:05:38Z). Read dead
  2026-11-23 against `28ce75a`, where no such test stands: `6345b46`
  (2026-11-21T19:14:07Z) removed it, and the check it named is planted by
  `tests/test_load_time_checks.py`. The row now cites that file's
  `frame-maximum-past-the-length-field` row (#35).

### Where the registries are

- **"The registries are the `CASES` list in `tests/support/backends.py` and
  the `CODECS` list in `tests/support/codecs.py`; each entry names an
  implementation and the properties it is expected to break."** Under *How to
  read a citation*, with the command after it, `grep -n -A3 "_case("
  tests/support/backends.py tests/support/codecs.py`, both in this wording
  from `b78c76e` (2026-11-06T23:33:50Z). Read dead 2026-11-09 against the tree
  this entry's commit leaves, where the conformance suite, its violators and
  its support modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The sentence now names `CASES` in `tests/cases.py`,
  which starts from the package's `MEMORY_CASES`, and the command reads all
  three files.
- **"Any store not registered in `tests/support/backends.py`."** The bold lead
  of a bullet under *What the suite does not show*, in this wording from
  `634c5cf` (2026-11-06T22:59:16Z). Read dead 2026-11-09 against the tree this
  entry's commit leaves, where the conformance suite, its violators and its
  support modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). It now names `tests/cases.py`.
- **"The repository's root `conftest.py` hands both to the suite."** Under
  *How to read a citation*, after the sentence naming the registries, in this
  wording from `bc4001f` (2026-11-09T21:14:03Z). Read dead 2026-11-09 against
  the tree this entry's commit leaves, where `ration.conformance.plugin` fills
  the suite's registries in every run: the package's own cases and frame
  codecs, and beside them the stores its caller returns from the hook
  `pytest_ration_cases`. This repository's root `conftest.py` enables the
  plugin and returns `CASES` (#21). The root `conftest.py` hands the plugin
  one registry, and the sentence now says so and that the plugin hands the
  suite both.

### Paths to the suite

- **Every other `tests/conformance/`, `tests/support/backends.py`,
  `tests/support/codecs.py`, `tests/violators.py`, `tests/permitted.py` and
  `tests/frame_violators.py` on the page,** including the **Describes** list
  and the test ids in the property tables. Nineteen lines, where the dead text
  is the path, from `634c5cf` (2026-11-06T22:59:16Z), `b78c76e`
  (2026-11-06T23:33:50Z), `5f10f67` (2026-11-09T16:19:23Z) and `93183f4`
  (2026-11-09T18:38:31Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). Each path now reads as it moved, by the rule in the
  README's *Paths to the suite* entry above, and the **Describes** list gains
  `src/ration/conformance/postgres_violators.py` and `tests/cases.py`. The
  **Reviewed** line is unchanged: it is a reading of its own day, and
  re-reading the page at a new head is separate work (#18).

### The review stamp, and the command that reads from it

The first entry was true when it was moved: a reading is a statement about
the commit it names, and this one names `73428ba`. It is moved because the
page now carries a second reading, at `e73cf2a` on 2026-11-10 (#18), and a
page stamped twice in its header would leave the command beneath the stamp
with two commits to read from.

- **"2026-11-06 at `73428ba` - first reading: every test this page names was
  run at that commit against the in-memory cases, DuckDB and a real Postgres
  with `RATION_REQUIRE_POSTGRES=1`, and each one passed, failed under strict
  xfail for the violator registered against its property, or was skipped
  where a store has no in-process seam for the deterministic gate"** The
  value of the **Reviewed** line, from `634c5cf` (2026-11-06T22:59:16Z), in
  this wording from `b78c76e` (2026-11-06T23:33:50Z). The line now names the
  second reading and points here for the first.
- **`git log --oneline 73428ba..HEAD -- src/ration tests`** The command under
  the header, from `634c5cf` (2026-11-06T22:59:16Z). Its paths were read dead
  2026-11-10 against the page at `e73cf2a`: they leave out the root
  `conftest.py`, which the page has described under *How to read a citation*
  since `bc4001f` (2026-11-09T21:14:03Z), so a change to that file alone would
  have answered empty, which the sentence after the command reads as nothing
  the page describes having moved. Its commit was true at `e73cf2a`, where
  the stamp still named `73428ba`, and is moved with the stamp, as the entry
  above is. It now reads from `e73cf2a` and names `conftest.py`, which the
  **Describes** list gains.

### The substrate's properties

- **"Four numbered properties hold of it, and the operation itself is a
  fifth:"** Under *The substrate: one key, compare-and-set against a version*,
  the sentence before the table, from `634c5cf` (2026-11-06T22:59:16Z). Read
  dead 2026-11-10 against `src/ration/contract.py` at `e73cf2a`, whose
  docstring, in its wording from `cbe4ba6` (2026-11-09T15:50:34Z), states the
  operation unnumbered and says the suite decides it as two properties of its
  own, `compare-and-set` and `atomicity`. The table's first two rows are those
  two, so the operation is two of the six rows, not a fifth property. The
  sentence now says so.

### A conflict's version

Both entries were found by the cold review of the pull request that re-stamped
the page at `e73cf2a` (#18).

- **"A conflict's version is not the key's current version."** The bold lead
  of the paragraph after the substrate's table, from `634c5cf`
  (2026-11-06T22:59:16Z). Read dead 2026-11-10 against `src/ration/memory.py`
  and `src/ration/duckdb_store.py` at `e73cf2a`: `MemoryStore` answers a
  refusal with `Conflict(reading.version)` and `DuckDBStore` with
  `Conflict(self._version_now(key))`, the key's current version, and the
  compare-and-set test tightened to the current version passes `correct`,
  `duckdb` and `postgres`. `Conflict` in `src/ration/contract.py` says the
  field is not a promise about the current version, not that it never is.
  The lead now says the version is not promised to be the current one.
- **"so the test tightened to the current version fails it and no other
  registered store."** In the same paragraph, in this wording from `e0604ee`
  (2026-11-09T19:00:29Z), its last words "no other registered store" from
  `93183f4` (2026-11-09T18:38:31Z). Read dead 2026-11-10 against a run at
  `e73cf2a` with the test's three `assert refused.version in versions_held`
  replaced by `assert refused.version == store.read(key).version`: it fails
  `previous-version`, and `create-always`, `echoes-expected` and
  `conflict-writes`, registered stores, fail it too, under strict xfail. The
  sentence now says no other correct store.

### The frame's use of the contract

- **"It leans on the contract once: a lease version, which property 1 makes
  monotonic and never reused, is a sender's epoch."** Under *The frame: a
  checked carrier, with no state of its own*, from `634c5cf`
  (2026-11-06T22:59:16Z). Read dead 2026-11-10 against `src/ration/frame.py`
  at `e73cf2a`, which says where a sender's epoch comes from is the sender's,
  names a lease version as the right source, and does not check where the
  number came from. Found by the cold review of the pull request that
  re-stamped the page (#18). The sentence now says the frame leans on the
  contract as a recommendation and checks no epoch's source.

### What the suite does not show

- **"Any store not registered in `tests/cases.py`."** The bold lead of a
  bullet under *What the suite does not show*, in this wording from `f99e485`
  (2026-11-09T20:52:08Z). Read dead 2026-11-10 against
  `src/ration/conformance/plugin.py` at `e73cf2a`, from `36c0ea9`
  (2026-11-09T22:14:03Z) (#21): a store any project returns from the hook
  `pytest_ration_cases` is judged by the suite in that project's run, so a
  store not in `tests/cases.py` is no longer outside what the suite can show.
  The lead now names a store no run has judged, the bullet says this
  repository's run judges the stores in `tests/cases.py`, and its last
  sentence keeps its words and gains a clause naming the plugin and the
  README's *Running the suite against your own store*.

### The frame's suite

- **"Only a frame's one canonical text is read; any other string is refused as
  `malformed-text` before a frame check runs"**. A cell of the frame's table
  under *The frame: a checked carrier, with no state of its own*, from
  `634c5cf` (2026-11-06T22:59:16Z). Read dead 2026-11-21 against the tree this
  entry's commit leaves, where `src/ration/frame.py` states a maximum of 1 MiB
  of body, refuses past it as `oversized`, the tenth control, as its third
  check of eight, and refuses a text longer than the largest frame's as
  `oversized` before it reads a character (#36). The cell now names
  `oversized` for a string longer than the largest frame's text. A list that
  only gained a member, such as a row's violators, still states what it did
  and is not recorded here.

## CHANGELOG.md

### The header

- **"One section, *Installing, and the first upload's own page*, holds
  sentences moved while still true, and says why."** The last sentence of
  the paragraph headed "Not a release log", from `d00a8b3`
  (2026-11-10T01:11:28Z). Read dead 2026-11-10 against this file as this
  entry's commit leaves it, where the section *The review stamp, and the
  command that reads from it*, under `docs/design/coordination-substrate.md`,
  holds a sentence moved while still true as well (#18). Found by the cold
  review of that pull request. The sentence now names both sections.

## pyproject.toml

### The pytest options

- **`testpaths = ["tests"]`**, with the comment beneath it, **`The suite
  imports its own support modules by package path, so the repository root has
  to be importable.`** Both in this wording from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The suite is collected from `src/ration/conformance`
  before `tests`, and the root stays importable because this repository's
  tests import `tests.cases` and `tests.support`, which the comment now says.

## Docstrings and comments

Moved here as #20's body asks while review finding 4 on #19, whether a
rewritten docstring's old text belongs in this file, is open. Comments that
cited a moved path are listed beside the docstrings.

### Sentences whose meaning moved

- **`Every implementation the suite runs against, and what each is expected to
  fail.`** with **`so the registry below is the suite's actual subject`** and
  **`A new backend is added here and runs what is already written.`** The
  docstring of `tests/support/backends.py`, now
  `src/ration/conformance/support/backends.py`: the first and third from
  `9ada7a1` (2026-10-29T00:51:42Z), the second in this wording from `93183f4`
  (2026-11-09T18:38:31Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The module now builds each case and holds the
  package's `MEMORY_CASES`, and the docstring says a backend is added to a
  caller's registry.
- **"There are two registries and one mechanism. A test that takes `backend`
  runs against every store in `tests/support/backends.py`; a test that takes
  `codec` runs against every frame codec in `tests/support/codecs.py`."** The
  docstring of `tests/conftest.py`, from `9ada7a1` (2026-10-29T00:51:42Z).
  Read dead 2026-11-09 against the tree this entry's commit leaves, where the
  conformance suite, its violators and its support modules are the package
  `ration.conformance`, under `src/ration/conformance/`, and this repository's
  registry of stores is `tests/cases.py` (#20). The mechanism and its
  docstring are now `src/ration/conformance/conftest.py`, where the paragraph
  says each fixture runs what its caller registered. `tests/conftest.py` is
  gone: this repository's cases are registered by the root `conftest.py`, so a
  run of one suite module by path is handed them too.
- **`The conformance suite.`** with **"Every property in `conformance/` ships
  alongside an implementation in `violators.py` that breaks exactly that
  property and is expected to fail it"** The docstring of `tests/__init__.py`,
  from `9ada7a1` (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree
  this entry's commit leaves, where the conformance suite, its violators and
  its support modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). `tests/` is now this repository's tests and its
  caller of the suite, and the docstring says so.
- **"Everything else in `tests/` enforces that rule for the contract."** The
  docstring of `tests/test_the_suite_discriminates.py`, from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). It now names the suite in `src/ration/conformance/`.
- **"a test that did `from tests.conftest import ...` could bind a second,
  empty copy"** The docstring of `tests/support/declared.py`, now
  `src/ration/conformance/support/declared.py`, from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The state is now filled by the suite's own conftest,
  which this repository's run imports as `ration.conformance.conftest`, so
  that import binds the same module and no longer illustrates the hazard. The
  sentence now states the hazard without an example: the name pytest gives a
  conftest depends on the import mode and the rootdir.
- **"by the mechanism `conftest.py` uses for the contract"** The docstring of
  `tests/test_postgres_killed_connection.py`, from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). The `conftest.py` beside it no longer holds the
  mechanism, so the sentence names `src/ration/conformance/conftest.py`.
- **"filtered from the registry in `tests/support/backends.py`"** in the
  docstring of `tests/test_lease.py`, in this wording from `93183f4`
  (2026-11-09T18:38:31Z), and **"registry in `tests/support/backends.py` on
  purpose"** in a comment in `tests/support/crossprocess.py`, from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-09 against the tree this entry's
  commit leaves, where the conformance suite, its violators and its support
  modules are the package `ration.conformance`, under
  `src/ration/conformance/`, and this repository's registry of stores is
  `tests/cases.py` (#20). Both now name `tests/cases.py`.

### The registries, once a plugin fills them

- **`The cases a run judges, as its caller handed them to the suite.`** with
  **"This repository's caller registers the package's in-memory cases, DuckDB
  where its driver imports, and Postgres where a server is named. The caller
  calls `register` before collection"** The docstring of
  `src/ration/conformance/support/registry.py`, and with them the sentence its
  refusal of an empty registry printed, **"The caller registers its cases with
  `ration.conformance.support.registry.register` before collection."** All
  from `f99e485` (2026-11-09T20:52:08Z). Read dead 2026-11-09 against the tree
  this entry's commit leaves, where `ration.conformance.plugin` fills the
  suite's registries in every run: the package's own cases and frame codecs,
  and beside them the stores its caller returns from the hook
  `pytest_ration_cases`. This repository's root `conftest.py` enables the
  plugin and returns `CASES` (#21). The docstring now names the plugin as what
  calls `register`, and the refusal tells a reader to enable the plugin.
- **"A test that takes `backend` runs against every store its caller
  registered; a test that takes `codec` runs against every frame codec its
  caller registered. Both are read from `support/registry.py`, which the
  caller fills before collection."** The docstring of
  `src/ration/conformance/conftest.py`, from `f99e485` (2026-11-09T20:52:08Z).
  Read dead 2026-11-09 against the tree this entry's commit leaves, where
  `ration.conformance.plugin` fills the suite's registries in every run: the
  package's own cases and frame codecs, and beside them the stores its caller
  returns from the hook `pytest_ration_cases`. This repository's root
  `conftest.py` enables the plugin and returns `CASES` (#21). A caller now
  registers no frame codec, and the paragraph says the plugin fills both
  registries.
- **`This repository's registries, handed to the suite the package ships.`**
  with **"What this file adds is the one choice the package leaves to its
  caller: which cases a run judges. Here that is every store in
  `tests/cases.py` and every frame codec the package defines."** The docstring
  of the root `conftest.py`, from `bc4001f` (2026-11-09T21:14:03Z). Read dead
  2026-11-09 against the tree this entry's commit leaves, where
  `ration.conformance.plugin` fills the suite's registries in every run: the
  package's own cases and frame codecs, and beside them the stores its caller
  returns from the hook `pytest_ration_cases`. This repository's root
  `conftest.py` enables the plugin and returns `CASES` (#21). The package's
  own cases and its codecs are no longer the caller's choice, and the
  docstring says the file enables the plugin and answers its hook.
- **"Which cases a run judges is its caller's registry; this repository's is
  `tests/cases.py` in the source tree."** with **"A caller's registry starts
  from these, so a run that judges any store also shows each violator below
  failing its property beside the correct store passing."** The docstring of
  `src/ration/conformance/support/backends.py` and the comment above
  `MEMORY_CASES` in it, from `f99e485` (2026-11-09T20:52:08Z). Read dead
  2026-11-09 against the tree this entry's commit leaves, where
  `ration.conformance.plugin` fills the suite's registries in every run: the
  package's own cases and frame codecs, and beside them the stores its caller
  returns from the hook `pytest_ration_cases`. This repository's root
  `conftest.py` enables the plugin and returns `CASES` (#21). A caller's own
  list need not start from `MEMORY_CASES`, since the plugin registers them
  first; the two now say so.
- **"which stores a run judges is the caller's decision"** in the docstring of
  `src/ration/conformance/support/registry.py`, and **"which cases a run
  judges is the caller's decision"** in the docstring of `tests/cases.py`,
  both from `f99e485` (2026-11-09T20:52:08Z). Read dead 2026-11-09 against the
  tree this entry's commit leaves, where `ration.conformance.plugin` fills the
  suite's registries in every run: the package's own cases and frame codecs,
  and beside them the stores its caller returns from the hook
  `pytest_ration_cases`. This repository's root `conftest.py` enables the
  plugin and returns `CASES` (#21). The package's own cases are no longer the
  caller's to decide, so both now say which cases beside the package's own;
  found by the cold review of this entry's pull request.
- **"which the root `conftest.py` registers with that suite"** in the
  docstring of `tests/__init__.py`, from `bc4001f` (2026-11-09T21:14:03Z).
  Read dead 2026-11-09 against the tree this entry's commit leaves, where
  `ration.conformance.plugin` fills the suite's registries in every run: the
  package's own cases and frame codecs, and beside them the stores its caller
  returns from the hook `pytest_ration_cases`. This repository's root
  `conftest.py` enables the plugin and returns `CASES` (#21). The plugin
  registers the cases the root `conftest.py` returns, and the sentence now
  says the root `conftest.py` hands them to the suite through it.

### Paths only

- **The moved paths in the docstrings and comments of
  `src/ration/__init__.py`, `contract.py`, `duckdb_store.py`, `frame.py` and
  `lease.py`; of the moved `frame_violators.py`, `permitted.py`,
  `support/preemption.py`, `test_atomicity.py` and `test_frame_text.py`; and
  of `tests/support/crossprocess.py`, `tests/test_duckdb_single_process.py`,
  `tests/test_postgres_conflict_version.py` and
  `tests/test_postgres_cross_process.py`.** Twenty lines, where the dead text
  is the path, from `9ada7a1` (2026-10-29T00:51:42Z), `bdc73ff`
  (2026-10-30T18:13:39Z), `ad14ac6` (2026-10-30T18:28:26Z), `f1ff356`
  (2026-11-09T16:03:05Z) and `93183f4` (2026-11-09T18:38:31Z). Read dead
  2026-11-09 against the tree this entry's commit leaves, where the
  conformance suite, its violators and its support modules are the package
  `ration.conformance`, under `src/ration/conformance/`, and this repository's
  registry of stores is `tests/cases.py` (#20). Each path now reads as it
  moved, by the rule in the README's *Paths to the suite* entry above.

### The frame's maximum

- **"frame property 1, the declared length, is checks 1, 3 and 5; frame
  property 2, a flipped bit, is check 4; frame property 3, an unknown version,
  is check 2; frame property 4, an unregistered kind, is check 6; frame
  property 5, the sequence, is check 7"** with **"whose refusal comes before
  any of the seven"**, in the docstring of `src/ration/frame.py`, from
  `7a2af57` (2026-11-09T15:56:32Z), and the numbering of its list of checks
  from 3 on, from `9ada7a1` (2026-10-29T00:51:42Z). Read dead 2026-11-21
  against the tree this entry's commit leaves, where `src/ration/frame.py`
  states a maximum of 1 MiB of body, refuses past it as `oversized`, the tenth
  control, as its third check of eight, and refuses a text longer than the
  largest frame's as `oversized` before it reads a character (#36). The
  maximum is check 3, the checks after it moved down one, and the paragraph
  maps frame property 1 to checks 1, 3, 4 and 6.
- **"the seven checks above run on its bytes exactly as they run on a
  body's"**, **"Its refusal is `malformed-text`, and it comes before every
  frame check"** and **"The bytes the text form holds, or `malformed-text` for
  any other string."** The docstring of `src/ration/frame.py` and of
  `FrameCodec.from_text`, all from `bdc73ff` (2026-10-30T18:13:39Z). Read dead
  2026-11-21 against the tree this entry's commit leaves, where
  `src/ration/frame.py` states a maximum of 1 MiB of body, refuses past it as
  `oversized`, the tenth control, as its third check of eight, and refuses a
  text longer than the largest frame's as `oversized` before it reads a
  character (#36). They now say eight, name `oversized` for an over-long text,
  read first, and `malformed-text` for every other refusal of the text.
- **"The text form has six of its own"**, in the docstring of
  `src/ration/conformance/frame_violators.py`, from `ad14ac6`
  (2026-10-30T18:28:26Z). Read dead 2026-11-21 against the tree this entry's
  commit leaves, where `src/ration/frame.py` states a maximum of 1 MiB of
  body, refuses past it as `oversized`, the tenth control, as its third check
  of eight, and refuses a text longer than the largest frame's as `oversized`
  before it reads a character (#36). It now says seven, the seventh being
  `walks-before-bounding`, beside `no-ceiling` for the length check.
- **"A reader of it must refuse every string that is not the text form as
  `malformed-text`, before any frame check"**, in the docstring of
  `src/ration/conformance/test_frame_text.py`, from `bdc73ff`
  (2026-10-30T18:13:39Z). Read dead 2026-11-21 against the tree this entry's
  commit leaves, where `src/ration/frame.py` states a maximum of 1 MiB of
  body, refuses past it as `oversized`, the tenth control, as its third check
  of eight, and refuses a text longer than the largest frame's as `oversized`
  before it reads a character (#36). It now says a string longer than the
  largest frame's text is refused as `oversized`, and every other as
  `malformed-text`.

### The test register's sweep

- **"against every store that is not a violator"**, the first line of the
  docstrings of `tests/test_lease.py`, `tests/test_pool.py`,
  `tests/test_publish.py` and `tests/test_addressing.py`, and **"What it runs
  against is every case declaring no violations"** in `tests/test_lease.py`,
  all from `9ada7a1` (2026-10-29T00:51:42Z). Read dead 2026-11-23 against the
  tree this entry's commit leaves, where the test sweep removed the cases both
  of its readers and its plant passes showed another kept case covers (#35).
  `previous-version` runs only the consumer tests a plant in its
  compare-and-set turned red, and a test of the arguments runs the in-memory
  store alone.
- **"each store in `_BUILDS` names the rules it breaks and is
  `xfail(strict=True)` against every test holding one"** and **"Run the test
  against every build"**, in `tests/test_postgres_killed_connection.py`, from
  `9ada7a1` (2026-10-29T00:51:42Z). Read dead 2026-11-23 against the tree this
  entry's commit leaves, where the test sweep removed the cases both of its
  readers and its plant passes showed another kept case covers (#35). A test
  runs the correct build and the builds that break its rule, and one named
  build beside them.
- **"What keeps it honest is the second test below"** and **"Calibrates the
  probe rather than the store, and must run first"**, in
  `tests/test_postgres_cross_process.py`, from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-23 against the tree this entry's
  commit leaves, where the test sweep removed the cases both of its readers
  and its plant passes showed another kept case covers (#35). The harness test
  reads the correct store's verdict from its own run, and the naive store's
  test is the last.
- **"It is asserted twice -- once against raw `duckdb.connect` and once
  through `DuckDBStore`"**, in `tests/test_duckdb_single_process.py`, from
  `9ada7a1` (2026-10-29T00:51:42Z). Read dead 2026-11-23 against the tree this
  entry's commit leaves, where the test sweep removed the cases both of its
  readers and its plant passes showed another kept case covers (#35). It is
  asserted against the engine, beside its control.
- **"without it the two tests above prove far less"** and **"would satisfy
  both assertions above"**, in the docstring of
  `test_the_file_is_openable_once_this_process_lets_go` in
  `tests/test_duckdb_single_process.py`, from `9ada7a1`
  (2026-10-29T00:51:42Z). Read dead 2026-11-23 against the tree this entry's
  commit leaves, where one test of the refusal stands above it (#35). It now
  says the test above, and its assertion.
