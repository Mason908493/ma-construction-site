# Claude Code prompt — clear the retired landscaping brand from Instagram, Facebook and Google

**Paste this whole block into Claude Code. It does the clicking; you approve the result.**

> **Reviewed by Fred, 2026-12-21.** Four changes from the first draft, all marked ⚠️ below:
> Task 1 now archives **eleven** posts, not three (the verdict list in the audit is eleven; the
> plan staggered them across two passes, but archiving all of them in one session leaves the grid
> at exactly 24 posts either way — and it is the only way the profile finishes with **zero**
> references to the retired business, which is the acceptance test). Task 3 is a corrected
> do-not-touch list. Task 5 (Highlights) is new. One caption no longer publishes an unconfirmed
> claim.

> **⚠️ Second review by Fred, 2026-12-21 — this revision.** Six things were wrong or missing in the
> twelve-task version, all corrected and marked ⚠️ below.
> **(1) Task 5b is new** — the Instagram **bio website link** still points at the dead
> `malandscapingatx.com` Wix page, and the **profile photo** still sits on a blurred putting-green
> backdrop. Those are the two worst things left on that profile and neither was in any task.
> **(2) Task 8b is new** — the Facebook Page's **name, username, category, About text and website
> link** were never checked by anyone. **(3) Task 10b is new** — the Google profile's **existing**
> landscaping categories and services are *removed*, not merely outnumbered by new ones.
> **(4) The Google description no longer contains a phone number** — Google's own rules for that
> field forbid numbers and links, and the number is unresolved anyway. **(5) The Google opening
> hours are no longer asserted** — no record anywhere states them. **(6) 28 Mar 2025 is
> disambiguated** — there are **two** posts on that date and only one of them goes.
> Work is now ordered Google → Instagram → Facebook; see the Run order below.

---

You are working on Mason Aaron's Instagram account **@ma.construction.tx** (formerly
`m.a.landscapingatx`) in the already-open Chrome window. That window is logged in. Work only in
that window — do not open a new profile, do not sign in, do not ask for a password.

## Run order — ⚠️ work in this order

Nothing here depends on anything else, so the order is decided by one thing: **Google is the only
platform where someone else's clock is running.** Its name-change review can take days.

1. **Google first, starting with Task 9.** Submit the name change before anything else in this
   document. It is the highest-value fix on any of the three profiles and it is the only one that
   has to be reviewed by a stranger.
2. **Then the rest of the Google block in the same sitting** — Tasks 11, 10, 10b, 12. The name
   change (Task 9) and the address city change (Task 11) are both review-triggering edits; land
   them together rather than making Google run two cycles, and get all the Google fields done
   before the profile can go into a pending-review state that locks the others.
3. **Then Instagram** — Tasks 1, 2, 5, 5b. Start with **Task 5b**: the dead website link in the bio
   is the single worst thing on that profile.
4. **Then Facebook** — Tasks 6, 7, 8, 8b.
5. **Then the report** — Task 4, the Facebook report block, the Google report block, and the final
   sweep at the end.

A full audit of the account is done. Your job is to execute it. The audit is in
`/opt/data/brain/social/audit/FRED-ANALYSIS.md` if you are on the server side, and its verdicts
are restated below so you do not need it.

## Ground rules

- **ARCHIVE, never delete.** Instagram's archive is reversible and keeps every like and comment.
  If you cannot find Archive for a post, stop and report it — do not fall back to Delete.
- **Paste captions exactly.** Do not retype, do not paraphrase, do not "improve" the wording.
  Instagram allows 2,200 characters; every caption below is well inside that.
- **`{city}` is a placeholder.** Fill it from the project register. ⚠️ **If you cannot determine the
  city, do not publish the raw placeholder** — publish the line without it (drop the trailing
  `{city}.`) and flag it. A visible `{city}` on a live caption is worse than one word missing.
  Never guess a city. ⚠️ If the project register is not available in your environment, say so at
  the top of the report — all eight Task 2 captions depend on it.
- **One post at a time, and verify after each.** Open the post, make the change, reload, and read
  the caption back. A caption that did not save is the failure mode here.
- **Screenshot every change** into `~/Desktop/ig-cleanup/` named for the post date.
- **Report honestly.** "Could not find Archive for the 15 Apr 2025 post" is a useful result. An
  invented success is not.

## When something does not work — do not stall, do not improvise

You will hit screens that do not look like they are described here. That is expected. Handle it
this way, in order:

1. **Try the stated route once.** If the Archive option is not where it says, look for it under the
   post's `⋯` menu, then under an edit control on the post itself.
2. **If you still cannot find it, do NOT guess and do NOT substitute.** Do not use Delete in place
   of Archive. Do not edit a caption you were told to leave alone. Do not archive a post that is on
   the keep list. A wrong change to a live account is much worse than a change not made.
3. **Move to the next task** and finish everything you *can* do. One blocked post does not stop the
   other nine.
4. **Record it** in the report under FAILED, with the exact screen, the exact wording on it, and
   what you tried. That is a real result and it is useful.
5. **Screenshot the screen you are stuck on** even when you cannot proceed. The screenshot is how
   someone else diagnoses it without re-walking the whole thing.

**Never invent a success.** If a caption did not save, say it did not save. If a post is still on
the grid, say it is still there. The report's whole value is that a claim in it can be trusted.

**If the Chrome window is not logged in, or shows a login page, or a password prompt: STOP.** Report
it and stop. Never enter credentials, never accept one, never ask for one.

## Task 1 — Archive these eleven posts

⚠️ **Eleven, not three.** The audit's verdict is that eleven posts come off the grid (the eleven
below). Archiving all of them in one session leaves **24** posts visible, which is the target the
plan works toward.

Nothing is deleted. Archive is two taps per post and is fully reversible, likes and comments intact.

**1a — the retired name is inside the image or video (no caption edit can reach it):**

| Date | Why |
|---|---|
| 25 Dec 2025 | Christmas graphic — "FROM M.A. LANDSCAPING & OUTDOOR LIVING" is printed inside the image |
| 15 Apr 2025 | Patio video — the retired name is burned into the video's own on-screen text |
| 28 Mar 2025 — ⚠️ **the second one, the "Welcome to M.A Landscaping & Outdoor Living" collage** | ⚠️ **There are two posts dated 28 Mar 2025.** This is the welcome collage under the MA monogram — it goes. The **other** 28 Mar 2025 post is a pergola over a rebuilt backyard and it **stays** (Task 3). Open both, screenshot both, and if you cannot tell which is which, stop on that one post and report it rather than guess. |

**1b — the caption names the retired business, or the post sells the retired landscaping service:**

| Date | Why |
|---|---|
| 4 Mar 2026 | Putting-green reel — the retired service, framed as a homeowner amenity |
| 4 Feb 2026 | Turf and stepping pads — the same turf work reads better in the 5 Jan 2026 and 21 Jul 2025 posts |
| 2 Dec 2025 | Fertiliser video — explains a lawn-care service the new business does not sell |
| 27 Nov 2025 | Thanksgiving graphic over a covered patio |
| 19 Nov 2025 | Front-yard planting refresh — plants and mulch only, no structural story |
| 10 Nov 2025 | Putting green and turf on a hillside |
| 21 Oct 2025 | Putting green with two flags — caption also names the retired business |
| 24 Sep 2025 | Sport court and play area — a homeowner's backyard, not an investor's scope |

Open the post → `⋯` (three dots) → **Archive**. Confirm each one is off the grid afterwards.

## Task 2 — Fix these eight captions

Replace the caption text with exactly what follows. Grouped in the order given. These are the
only eight posts on the account whose captions still name the retired business.

### 7 Feb 2026 — paver patio and retaining edge
```
Paver patio and retaining edge. {city}.

Took out the old surface, re-graded, and set a new base before a single paver went down.
The curved edge is a retaining course, not a border. It holds the grade.

Drainage runs away from the house. That is the part nobody photographs.

Free walk before you buy, fixed price within 12 hours of it.

#cedarpark #austincontractor #paverpatio #hardscape #retainingwall #centraltexas #austinremodel #generalcontractor
```

### 22 Jan 2026 — front-yard hardscape
```
Front yard, cleaned up. {city}.

Stone edging, rock beds, plant selection, and a concrete walkway that takes you to the door
instead of across the grass.

We re-shaped and levelled the beds first, which is why the edges still read straight a year later.

Pre-listing refresh or a house you are keeping. Same crew either way.

#cedarpark #austintx #curbappeal #hardscape #austinrealestate #generalcontractor #centraltexas #landscaping
```

### 5 Jan 2026 — putting green and outdoor kitchen
```
Putting green and outdoor kitchen. {city}.

Both built, not bought. The green sits on a compacted base with a drainage layer under it,
and the kitchen counters are masonry with a stainless insert set into them.

That is the difference between a feature that lasts and one that moves after a season.

Free walk before you buy, fixed price within 12 hours of it.

#cedarpark #austincontractor #outdoorkitchen #hardscape #puttinggreen #centraltexas #austinremodel #generalcontractor
```

### 11 Dec 2025 — the crew post — **hashtag only**
Change `#MAlandscaping` to `#MAConstruction`. **Leave every other word alone.** This is the only
post that reads as a person rather than a company and it is the second-best performer.

### 24 Nov 2025 — HOA and city permits
⚠️ **The unconfirmed claim is removed.** The draft said "engineered where the city requires it";
stamped engineering is a different thing from submitting permits and HOA paperwork, and the audit
flagged it as a claim not to republish without Mason's word. Do not put it back.
```
Permits and HOA approval, handled. {city}.

Most of the delay on an exterior project is paperwork, not labour. We do the plan drawings,
the submissions, and the follow-up with the city or the HOA.

Retaining walls, patios, fences, and full backyard remodels — drawn, submitted and approved to code.

Ask us before you buy the property and we will tell you what the city will want.

#cedarpark #austintx #permits #hoa #generalcontractor #austinrealestate #centraltexas #retainingwall
```

### 29 Oct 2025 — covered patio structure
```
Covered patio structure. {city}.

Black steel frame, wood ceiling, tied into the house so the load goes where it should
rather than onto the slab.

The ceiling is finished from underneath, so it looks deliberate from the yard and from the kitchen.

Free walk before you buy, fixed price within 12 hours of it.

#cedarpark #austincontractor #patiocover #steelframing #centraltexas #austinremodel #hardscape #generalcontractor
```

### 18 Oct 2025 — cedar patio cover and outdoor kitchen
```
Cedar cover and outdoor kitchen. {city}.

Cedar over a steel frame, a built-in grill and fridge set into a stone counter, and the
whole thing tied to the house's existing roofline.

Stone and wood together is the detail people notice. Getting the two to sit flush is the
detail that takes the time.

Free walk before you buy, fixed price within 12 hours of it.

#cedarpark #austincontractor #outdoorkitchen #cedar #centraltexas #austinremodel #hardscape #generalcontractor
```

### 16 Oct 2025 — grill built into a stone counter
```
Grill built into a stone counter. {city}.

The counter is masonry on a concrete base, with the grill dropped into a stainless insert
so it can be serviced or replaced without cutting the stone.

Built for Texas weather and used all year, not just in summer.

Ask for a scope and a schedule.

#cedarpark #austincontractor #outdoorkitchen #masonry #centraltexas #austinremodel #hardscape #generalcontractor
```

## Task 3 — Do NOT touch these

⚠️ **Corrected list.** These are the 24 posts that stay on the grid. Do not edit, archive or delete
any of them. If a caption among them still sounds like the old landscaping business, leave it —
those are handled by the new posts that come later, not by you today.

**Nothing except the eight in Task 2 gets edited. Nothing except the eleven in Task 1 gets
archived.** The 24 that stay:

```
15 Feb 2026   25 Jan 2026   14 Jan 2026   11 Jan 2026
22 Dec 2025    9 Dec 2025   22 Nov 2025    7 Nov 2025
25 Oct 2025   24 Oct 2025    9 Aug 2025    3 Aug 2025
24 Jul 2025   21 Jul 2025    7 Apr 2025   28 Mar 2025
7 Feb 2026 *  22 Jan 2026 *  5 Jan 2026 *  11 Dec 2025 *
24 Nov 2025 *  29 Oct 2025 *  18 Oct 2025 *  16 Oct 2025 *
```

`*` = the eight posts in Task 2 — caption text changes there, nothing else about them does.

⚠️ **28 Mar 2025 appears on both lists, and that is correct.** There are two posts on that date.
The one that stays is the **pergola over a rebuilt backyard**. The one that goes is the
**"Welcome to M.A Landscaping & Outdoor Living" collage**. Do not archive both and do not keep both.

**Four of the 24 that stay — 7 Nov 2025, 25 Oct 2025, 3 Aug 2025, 24 Jul 2025 — are written in the
retired hype voice ("lakeside view", "dream backyard", "grilling season"). They do not name the
retired business, so they are not urgent. Leave them.** They are queued for a plain-voice rewrite
later, not today.

⚠️ **One more thing about a post you are told to leave alone.** **25 Jan 2026** is on the keep list
and stays — but its caption promises *"professional 3D renderings"* and *"full design services"*,
and the audit flagged that as a claim nobody has confirmed this business sells. You are not to edit
it. **Report it**: name the post, quote the promise, and say it is still live and unconfirmed. It
goes in the report under SKIPPED so Mason can decide whether the claim stays up.

⚠️ **Four of the 24 (25 Jan 2026, 24 Nov 2025, 21 Jul 2025, 7 Apr 2025) are queued for a cover
change or a frame regroup**, which is work for a later pass, not this one. Leave them exactly as
they are.

## Task 4 — Report

Write `~/Desktop/ig-cleanup/REPORT.md`:

```
ARCHIVED:   list of the 11, with confirmation each is actually off the grid
EDITED:     list of the 8, with the caption read back after saving
FAILED:     anything you could not do, and the exact screen or error
SKIPPED:    anything you chose not to touch, and why
```

Then say, in one paragraph, whether the profile now has **zero** references to the retired
business — in captions or in images. That is the acceptance test for this whole job. ⚠️ Add to that
paragraph: whether the **bio website link** now points at the live site instead of
`malandscapingatx.com`, and whether the **profile photo** still has a putting-green background.
After Tasks 1, 2 and 5b it should pass; if it does not, name the post or the field that still fails.

## Task 5 — Rename the Instagram Highlights
The Highlights sit on the profile **above** the grid, so a visitor reads them before a single
photo. They are currently landscaping labels on a construction profile. Rename them in the app
(Instagram exposes no API for this — it is profile → tap the Highlight → `⋯` → **Edit highlight**).

Old label → new label:

| Old | New | Why |
|---|---|---|
| `Pools` | `Outdoor Living` | "Pools" reads as a homeowner amenity; the work is built outdoor space |
| `Turf & Greens ⛳️` | `Turf & Grade` | the golf glyph is the loudest "landscaper" signal on the profile; "grade" names the site work underneath |
| `Flower Beds 🌻` | `Beds & Edging` | edging and bed construction, not planting |

Rules for the new labels: **16 characters maximum**, no emoji (house rule — one glyph at most, and
only when it carries meaning), plain trade words, sentence case.

**The cover images need changing too.** A Highlight's cover is the first story in it, so a cover
that shows a putting green, bare planting or an empty pool undoes the rename on sight. Swap any
cover that:
- shows a putting green, turf, bare beds or planting as the main subject, or
- carries the retired business name anywhere in the frame.

Replace it with a build shot from the same Highlight if it has one — in-progress framing, the
crew, a before/after — or with a finished-construction frame. Any new cover must come from real
job photography. Same rule as the grid: archive, never delete, and never invent a photo.

**Two things to report rather than guess:**
1. The list above is the three labels that were read off the profile. **There may be more
   Highlights that were not visible in that read.** Count them on screen first and, if there are
   others, name each one back with its current label so the list can be completed before renaming.
2. If a Highlight contains no construction footage at all, say so — the right move may be to
   remove that Highlight rather than rename it, and that is Mason's call.

## Task 5b — ⚠️ The Instagram profile header (this was missing from the twelve tasks)

Task 5 fixes the Highlights. These two fields sit **above even those** and both still carry the
retired brand. They are the most visible things on the profile.

**1. The website link in the bio — the worst single thing on this profile.**
It currently reads `https://www.malandscapingatx.com`. That domain still resolves and redirects to
a Wix **"expired domain"** page, so every visitor who taps the link today lands on a dead site.
Replace it with the live site:

```
https://mason908493.github.io/ma-construction-site
```

Profile → **Edit profile** → Website. (A note in an earlier document said this can only be done on
a phone. That was wrong — it works in the browser.) ⚠️ Load the new URL once before you save, and
say in the report whether it returned a real page.

**2. The profile photo.**
The M·A monogram itself is fine and stays. The **background behind it is a blurred putting green**,
which reads as the old business the second anyone opens the profile. Replace it with the monogram
on a plain background — the same file Task 6 uses,
`/opt/data/brain/social/brand/profile-monogram.png`.

**3. Read back, change nothing.** The handle (`ma.construction.tx`), the searchable **Name** field
and the **bio text** are already correct per the audit. Read all three back into the report so the
finished state is provable — but do not edit them.

⚠️ **If `profile-monogram.png` is not reachable from your machine, report the exact paths you
searched and skip.** Do not substitute a job photo, do not invent a mark, and do not crop the
existing avatar. Half the run's value is that a claim in the report can be trusted.

---

# Tasks 6 to 8 — the FACEBOOK Page

Work in the same Chrome window. The Page is **M.A. Construction Services**, and it is already
signed in.

**Important difference from Instagram:** on Facebook you rewrite the **existing** posts. Do not
create new ones and do not archive anything. The Page has a real audience and the posts sit in a
different order — the grid rule that decides Instagram's first nine tiles does not apply here.

## Task 6 — Swap the profile picture

The Page profile picture is currently the old landscaping mark on a blurred putting-green
background. Replace it with the M.A. monogram on a plain background.

The file is already prepared at `/opt/data/brain/social/brand/profile-monogram.png`. If that path
does not exist in your environment, say so rather than substituting a different image.

Instagram keeps its own copy — ⚠️ the Instagram avatar is now handled by **Task 5b**, using the
same monogram file.

**⚠️ Where that file lives — read this before Task 5b, 6 or 7.**

The two images are on Mason's **server**, at `/opt/data/brain/social/brand/`. This run is happening
on his **Mac**, where those paths do **not** exist. Fred flagged this as the single most likely
failure in the whole run, because it silently takes out Tasks 5b, 6 and 7 — and the avatar stays on
a putting-green backdrop.

**So fetch them first, before you start those three tasks.** Both are published in Mason's own
repository and fetch over plain HTTPS:

```
mkdir -p ~/Desktop/ma-brand
curl -L -o ~/Desktop/ma-brand/profile-monogram.png \
  https://raw.githubusercontent.com/Mason908493/ma-construction-site/main/brand/profile-monogram.png
curl -L -o ~/Desktop/ma-brand/cover-monogram.png \
  https://raw.githubusercontent.com/Mason908493/ma-construction-site/main/brand/cover-monogram.png
```

Then verify both landed and are non-empty before uploading:
`ls -la ~/Desktop/ma-brand/` — expect roughly **34,000** bytes for the profile and **38,000** for the
cover. If either is missing or near-zero, **stop these three tasks and report it** — do not
substitute a different image, and do not proceed and claim it worked.


## Task 7 — Swap the cover photo

The cover is currently landscaping. Replace it with the branded construction cover — wide format,
"M.A. CONSTRUCTION SERVICES" gold on black, prepared at
`/opt/data/brain/social/brand/cover-monogram.png`.

**Do NOT set a custom domain or change any Page settings.** Photos only.

## Task 8 — Rewrite the Facebook captions

Same rule as Instagram: rewrite **only** the captions that name the retired business
("M.A Landscaping & Outdoor Living", "MA Landscaping", "MALandscaping"). Leave every other word of
every other post alone.

**Find them first.** Scroll the Page's post history and list each post that names the retired
business, with its date, before changing anything. Report that list. Then rewrite each one:

- Replace the retired name with **M.A. Construction Services**.
- Replace the hashtags `#MALandscaping` → `#MAConstruction` and `#MAOutdoorLiving` → remove it
  (it is a retired-brand tag with no equivalent).
- Keep everything else — including the body of the caption — exactly as it was. A Facebook caption
  that is working does not need to be re-written into trade copy.
- Do not change any caption that does not name the retired business, even if it sounds like the old
  landscaping voice. Those are queued for later.

**If a Facebook post has the retired name printed inside the image**, report it — you cannot fix
that by editing the caption, and it needs a decision from Mason. Do not delete it.

## Task 8b — ⚠️ The Facebook Page fields nobody checked

Tasks 6–8 change three things on the Page. A Page has far more fields than that, and every one below
can still carry the retired landscaping brand. **Read each one, report what it says, and change only
what the table says to change.** Delete nothing on the Page.

| # | Field | What to do |
|---|---|---|
| 1 | **Page name** | Report it. If it still reads anything like "M.A Landscaping & Outdoor Living", **do not attempt the rename in this run** — a Facebook Page name change is its own reviewed request, and a Page can only change its name a limited number of times. Screenshot it and hand it to Mason. |
| 2 | **Username / vanity URL** | Report it. If it is a landscaping username, **do not change it** — changing a Page username breaks every existing link to the Page. Report for Mason. |
| 3 | **Category** | Report it. If the category is a landscaping one (Landscaping, Lawn Care, Gardener), change it to **General Contractor** and add **Remodeler** and **Kitchen & Bath Remodeler**. |
| 4 | **About / Intro / Our Story** | Report the text verbatim. If it names the retired business, replace **only the name** with `M.A. Construction Services`. If it advertises landscaping services as current work, or claims the business is **licensed**, **stop** — report it and change nothing. |
| 5 | **Website / contact link** | If it points at the old landscaping domain, change it to `https://mason908493.github.io/ma-construction-site`. |
| 6 | **Photos and albums** | List every album that is landscaping-only or shows the retired name in the frame. Report them. Do not delete. |

⚠️ **Item 4 is the one to be careful with.** An unverified licensing claim on a public Page is a
bigger problem than an old logo; no licence number has ever been supplied for this business and
Texas does not license general contractors statewide. Report, do not fix.

## Report

Add a Facebook section to `~/Desktop/ig-cleanup/REPORT.md`:

```
FACEBOOK PROFILE PICTURE:  changed / not changed + what the new image is
FACEBOOK COVER:            changed / not changed
FACEBOOK PAGE NAME:        what the name field reads now
FACEBOOK USERNAME:         the vanity URL as it reads
FACEBOOK CATEGORY:         before → after (or "left, needs Mason")
FACEBOOK ABOUT:            verbatim, flagged if it sells landscaping or claims a licence
FACEBOOK WEBSITE LINK:     what it reads now
FACEBOOK ALBUMS:           any landscaping-only albums found
FACEBOOK CAPTIONS:         list of every post found naming the retired business,
                           with its date, and the caption read back after saving
FACEBOOK IMAGE-EMBEDDED:   any post whose image itself carries the retired name
FAILED:                    anything you could not do, and the exact error
```

---

# Tasks 9 to 12 — the GOOGLE BUSINESS PROFILE

Work in the same Chrome window. Go to **business.google.com** — Mason is signed in as
`m.aconstructionserv1@gmail.com`. The profile is **M.A. Construction Services** and it is **already
verified** (store code `03252169108805405410`, currently listed under "Austin, TX").

**This is an existing profile. Do not create a new one.** A duplicate listing is worse than a missing
one, and it is hard to undo. If you are asked to "Add business", **stop** — you are on the wrong
screen.

**There is no API for any of this.** Every change is made by hand in the browser. That is why it is
in this prompt.

## Task 9 — Fix the business name (do this first)

The name currently reads **"M.A. Construction Servicies"**. The last word is **misspelled**.

Change it to **`M.A. Construction Services`**. Nothing else in the field.

**Google may require a name change to be reviewed**, and may ask for a document. If it does, take a
screenshot of what it asks for and report it — do not upload a document, and do not fight it. If the
change is refused, report the exact wording and move on.

This is the single most important fix on the whole profile: the typo hurts search matching and reads
as careless.

⚠️ **This is the first thing you do in the entire run — before any Instagram or Facebook task.**
Google is the only platform here with a review clock, and this is the fix worth the most. Three
things to expect:

- Google may **hold the change for review**. That is normal. Submit it, screenshot the confirmation,
  and keep working — do not sit and wait for it.
- ⚠️ A name change on a verified profile can also trigger a **re-verification request** (video or
  postcard). If it does, screenshot exactly what it asks for, report it, and **do not start a
  verification** — that is Mason's to complete in person.
- ⚠️ Do the address city fix (Task 11) **in the same sitting as this one**. Both are
  verification-triggering edits and Google is less likely to run two review cycles than one.

## Task 10 — Fill in the profile

Paste exactly what is below. Do not rewrite it, do not "improve" the wording.

**About / description** — paste as one block:
```
M.A. Construction Services is a remodeling and site-work contractor based in Cedar Park, Texas. We do kitchens, bathrooms, decks, patios, masonry and site work for homeowners, investors and other builders across Cedar Park, Austin, Round Rock, Georgetown, Leander, Pflugerville, San Marcos and Buda. One crew handles the job from the first walk-through to the final clean-up. We frame, we finish, and we stay on it until it is right. Free walk-through and a written estimate, before you buy.
```

⚠️ **Two things were taken out of the earlier draft of this text and must not be put back:**

- **The phone number.** Google's own rules for the description field say it must not contain a phone
  number or a link — a number in this field can get the description rejected outright. The number is
  also unresolved (Task 11), so it must not be published in a second place. The phone belongs in the
  phone field.
- **The opening-hours sentence.** Hours have their own field (below), Google asks you not to repeat
  field data in the description, and the hours in the earlier draft were not sourced from anything.

⚠️ **"for homeowners, investors and other builders" replaces the earlier "for homeowners".** The
audience order for this business is investors → builders and property managers → homeowners. The
Instagram bio is already investor-focused and the Facebook Page description names investors and
builders; the Google text was the only place that made this look like a consumer-only contractor,
which is not the business.

**Categories** — primary **General Contractor**. Secondary: **Remodeler**, **Kitchen remodeler**,
**Bathroom remodeler**, **Deck builder**, **Masonry contractor**.

⚠️ **"Kitchen remodeler" and "Bathroom remodeler" are new in this revision.** Kitchens and bathrooms
are the two stated core services and the two highest-intent consumer searches in this trade, and the
original four categories would not have caught either one. The primary category drives most local
search, so it stays first.

**Hours** — ⚠️ **set them only if they are confirmed.** The setup sheet of record
(`brain/social/SETUP-SHEET.md`, §0) says business hours were **never recorded and must not be
invented**, and no later document records them. The figure supplied with this prompt is Monday to
Friday **8:00 AM – 5:00 PM**, Saturday and Sunday **Closed**, and it has no source behind it. If you
cannot confirm it from something on hand, **leave the Hours field exactly as it currently is and
report what it reads.** An invented hours field sends customers to a phone nobody is answering,
which is worse than an empty one.

**Service area** — enter these eight **city-level only**:
`Cedar Park, TX` · `Austin, TX` · `Round Rock, TX` · `Georgetown, TX` · `Leander, TX` ·
`Pflugerville, TX` · `San Marcos, TX` · `Buda, TX`
**Do not add a street address to a service-area entry.**
⚠️ The setup sheet lists four more documented service cities (**Hutto, Kyle, Killeen, Harker
Heights**) and "San Marcos to Killeen" is the range used on the Facebook Page. The eight above are a
safe subset and are what you enter; **report the mismatch** rather than extending the list
yourself — Kyle in particular is a job Mason has actually built.

**Services** — add all fifteen, one line each exactly as written:
```
Kitchen Remodeling — Full kitchen tear-out and rebuild: cabinets, counters, flooring, lighting and plumbing.
Bathroom Remodeling — Shower and tub replacement, tile, vanities, waterproofing and fixtures.
Home Additions — Room additions and bump-outs framed, dried in and finished to match the house.
Interior Remodeling — Walls, ceilings, flooring, trim and paint for single rooms or whole floors.
Deck Building — New decks and covered patios, from footings and framing to railings and stairs.
Deck Repair and Rebuild — Board replacement, railing repair, re-leveling and rot repair on existing decks.
Masonry Work — Brick, block and stone for walls, columns, planters and veneer.
Concrete Flatwork — Driveways, patios, walkways and slabs poured and finished.
Site Work and Grading — Clearing, grading, drainage and dirt work to prep a lot before building.
Retaining Walls — Block, stone and timber retaining walls built for drainage and load.
Framing — Structural framing for additions, garages and remodels.
Pergolas and Covered Patios — Wood and steel pergolas and patio covers built on site.
Fencing — Wood and metal fence installation and replacement.
Demolition and Haul-Off — Interior and exterior demo with debris removed from the property.
Punch-List and Finish Work — Trim, caulk, hardware and final touch-ups to close out a job.
```

⚠️ **Two of those fifteen have no job behind them anywhere in the record: `Home Additions` and
`Deck Repair and Rebuild`.** Nothing in the project register, the website's project cards or the
JobTread jobs shows an addition or a deck repair being built — the rest of the list maps to real
work on the account. Confirm with Mason before publishing those two lines; **if they are not
confirmed, leave those two out and say so in the report.** The other thirteen are backed. A service
on this list is a promise to take a job against it, and that is the same test the Instagram captions
had to pass.

⚠️ Note also that this is **additions to whatever is already in the Services section** — see Task
10b, which is where the landscaping services already on the profile get removed.

**Attributes** — set "locally owned" and "on-site services". **Skip anything that is not true.**

**Messaging** — **leave it OFF.** Do not enable it.

## Task 10b — ⚠️ Remove what the retired landscaping business left on the profile

Filling in the new fields is not enough on its own. This profile **was a landscaping profile** before
it was a construction one, and the old values sit in fields that nothing above changes. Adding four
construction categories next to a "Landscaper" category, or fifteen construction services next to
lawn care, does not clear the old brand — it just makes the profile longer.

Work down this list. **Report the value before you touch it, and after.**

1. **Categories.** Read the **full current list**, primary and secondary. **Remove every landscaping
   or lawn category** — "Landscaper", "Landscape designer", "Lawn care service", "Lawn sprinkler
   system contractor", "Gardener", "Sod supplier", anything of that kind — while leaving the
   construction ones in place. Report the list before and after. A landscaping category left behind
   will keep winning the wrong searches.
2. **Services.** Read the **full current service list**. **Remove every landscaping-only service** —
   landscape design, lawn care or mowing, sod or turf installation, irrigation or sprinklers,
   planting, mulch, putting-green installation. Report what was removed.
3. **Website field.** If it points at a landscaping domain (anything containing `malandscaping`) or
   at a page that no longer loads, replace it with
   `https://mason908493.github.io/ma-construction-site` — and **load the replacement once** before you
   move on. Say in the report what it read before and what it reads now.
4. **Social links.** Report every one. Remove or replace any that point at the old Instagram handle
   or the old Facebook Page. Instagram should point at `ma.construction.tx` if it is set at all.
5. **Old posts.** If the profile carries posts from the landscaping era, **list them — date and first
   line — and screenshot them. Do not delete them.** Google posts age off a profile on their own,
   and deleting is the one action on this platform that cannot be undone.
6. **Questions and answers.** If there is a Q&A section naming the retired business, report it. Do
   not answer and do not delete anything there.

## Task 11 — The address, and the phone number

**Address:** confirm it reads `1406 Vaughter Ln, Cedar Park, TX 78613`. The profile is currently
listed under **"Austin, TX"** — the city should be **Cedar Park**.

⚠️ **Changing the city on a verified profile is a re-verification trigger.** If Google asks you to
re-verify the address, screenshot the screen, report it, and **stop there** — do not start a
verification process. The address edit and the name change (Task 9) belong in the same sitting.

⚠️ **The address is a service-area business address.** The setup sheet is explicit that the street
address is not displayed publicly ("do not put the street address anywhere"). If the address is
currently hidden, **leave it hidden** — confirm the city, not the display of the street. Never add
the street address to a service-area entry.

**Phone — DO NOT TOUCH.** The business line is **512-317-6125**, but a second number,
**(512) 763-2391**, was given once and is **not confirmed**. Two different sessions were told two
different numbers. **Do not add, change or remove any phone number.** Report the field as it stands
and flag it — Mason resolves it himself.

**Email:** confirm it is `m.aconstructionserv1@gmail.com`.

## Task 12 — Photos and posts

**Upload what exists; do not invent a photo.** Any photo you upload must be real job photography
Mason already has. If you have none available, report that and skip — an empty gallery is better
than a wrong one.

**Do NOT use:** putting greens or turf golf shots, landscaping-only photos (planting, mowing, garden
beds), stock images, other companies' work, anything showing a licence plate or a client's address,
and any blurry, dark or sideways shot.

**Delete from the profile** any existing image that shows a putting green or is landscaping-only —
those are from the retired business.

⚠️ **Deleting a photo on Google cannot be undone.** There is no archive here, unlike Instagram.
Screenshot the whole gallery **before** you remove anything, and delete only images you have
confirmed show a putting green, turf as the subject, or landscaping-only work. If you are unsure
whether an image is job photography, **leave it and name it in the report.**

⚠️ **The profile logo and cover are photos too.** If the small logo beside the business name, or the
cover image, is still the old landscaping mark on a putting-green or lawn background, replace it with
the monogram file from `/opt/data/brain/social/brand/`. The same skip rule applies: if the file is
not reachable, report it and **leave the existing image alone** rather than substituting anything.

**Starter post** — if the Posts feature is available, publish the one below. ⚠️ **The phone number has
been taken out of it.** The number is unresolved (Task 11) and must not be published in a third place;
Google Posts let you attach a **Call** button that uses the profile's own phone field instead. **Do not
add a number to the post text.** It is real and it is true:
```
Deck season is here. We build new decks and repair old ones in Cedar Park, Leander and Round Rock. Ask for a walk-through and a written estimate.
```

## Report

Add a Google section to `~/Desktop/ig-cleanup/REPORT.md`:

```
GBP NAME:            changed / refused (with the exact wording Google gave)
GBP DESCRIPTION:     pasted / not pasted
GBP CATEGORIES:      the full list before, and what is set now
GBP CATEGORIES REMOVED:  every landscaping or lawn category that was on the profile
GBP HOURS:           set / left as it was + what it reads
GBP SERVICES:        how many landed, and whether Home Additions / Deck Repair were left out
GBP SERVICES REMOVED:    every landscaping-only service that was on the profile
GBP SERVICE AREA:    the cities now listed
GBP ADDRESS:         what it reads now, and whether the street address is hidden
GBP WEBSITE:         what it reads now (and what it read before, if it was a landscaping domain)
GBP SOCIAL / OLD POSTS / Q&A:   what was found
GBP PHONE:           UNTOUCHED - what it currently reads, for Mason to confirm
GBP PHOTOS:          uploaded / skipped + why ; which landscaping images were removed ; logo and cover
GBP POST:            published / skipped
FAILED:              anything you could not do, and the exact error
```

**The acceptance test for this section:** the profile no longer says "Servicies", the city reads
Cedar Park, **no landscaping category and no landscaping service is left on it**, the phone field is
untouched, and there is no putting-green photo left on it.

⚠️ **If the name change is still under review when you write this, say so** instead of calling it
done. "Submitted, awaiting Google review" is the correct and useful result.

## Final sweep — ⚠️ every place the old brand could still be hiding

Before you write the report, walk this list once and mark each item **fixed / checked-clean / found /
could-not-reach**. It is the answer to "is the old brand gone", and it is the part Mason will actually
read.

```
INSTAGRAM   profile photo ..............  Task 5b
            bio website link ..........  Task 5b  <- the dead malandscapingatx.com link
            Name field + bio text .....  Task 5b  (read back, expect already clean)
            Highlight labels + covers .  Task 5
            grid captions .............  Tasks 1-3

FACEBOOK    profile picture ...........  Task 6
            cover photo ...............  Task 7
            Page name .................  Task 8b
            username / vanity URL .....  Task 8b
            category ..................  Task 8b
            About / Intro text ........  Task 8b
            website / contact link ....  Task 8b
            photo albums ..............  Task 8b
            post captions .............  Task 8
            images with the name in ....  Task 8

GOOGLE      business name .............  Task 9
            categories ................  Tasks 10 / 10b
            services list .............  Tasks 10 / 10b
            description ...............  Task 10
            hours .....................  Task 10  (do not invent)
            website field .............  Task 10b
            social links / old posts / Q&A   Task 10b
            address + city ............  Task 11
            photos, logo and cover ....  Task 12

ELSEWHERE   The Meta Business portfolio is still named "M.A. Landscaping
            Business Manager". Not public-facing, but it is the last place the
            old name survives in the tooling. Renaming it happens in Business
            Manager and is Mason's to do - report it as still open, do not
            attempt it.

NOT TO BE   The phone number, on all three platforms. Unresolved between
TOUCHED     (512) 763-2391 and 512-317-6125. Mason's call, not yours.
```


