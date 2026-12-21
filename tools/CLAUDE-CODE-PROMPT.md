# Claude Code prompt — Instagram cleanup execution

**Paste this whole block into Claude Code. It does the clicking; you approve the result.**

> **Reviewed by Fred, 2026-12-21.** Four changes from the first draft, all marked ⚠️ below:
> Task 1 now archives **eleven** posts, not three (the verdict list in the audit is eleven; the
> plan staggered them across two passes, but archiving all of them in one session leaves the grid
> at exactly 24 posts either way — and it is the only way the profile finishes with **zero**
> references to the retired business, which is the acceptance test). Task 3 is a corrected
> do-not-touch list. Task 5 (Highlights) is new. One caption no longer publishes an unconfirmed
> claim.

---

You are working on Mason Aaron's Instagram account **@ma.construction.tx** (formerly
`m.a.landscapingatx`) in the already-open Chrome window. That window is logged in. Work only in
that window — do not open a new profile, do not sign in, do not ask for a password.

A full audit of the account is done. Your job is to execute it. The audit is in
`/opt/data/brain/social/audit/FRED-ANALYSIS.md` if you are on the server side, and its verdicts
are restated below so you do not need it.

## Ground rules

- **ARCHIVE, never delete.** Instagram's archive is reversible and keeps every like and comment.
  If you cannot find Archive for a post, stop and report it — do not fall back to Delete.
- **Paste captions exactly.** Do not retype, do not paraphrase, do not "improve" the wording.
  Instagram allows 2,200 characters; every caption below is well inside that.
- **`{city}` is a placeholder.** Fill it from the project register. If you cannot determine the
  city for a post, leave the placeholder in and flag it — never guess a city.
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
| 28 Mar 2025 | "Welcome to M.A Landscaping & Outdoor Living" — the origin post for a retired business |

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

**Four of the 24 that stay — 7 Nov 2025, 25 Oct 2025, 3 Aug 2025, 24 Jul 2025 — are written in the
retired hype voice ("lakeside view", "dream backyard", "grilling season"). They do not name the
retired business, so they are not urgent. Leave them.** They are queued for a plain-voice rewrite
later, not today.

## Task 4 — Report

Write `~/Desktop/ig-cleanup/REPORT.md`:

```
ARCHIVED:   list of the 11, with confirmation each is actually off the grid
EDITED:     list of the 8, with the caption read back after saving
FAILED:     anything you could not do, and the exact screen or error
SKIPPED:    anything you chose not to touch, and why
```

Then say, in one paragraph, whether the profile now has **zero** references to the retired
business — in captions or in images. That is the acceptance test for this whole job. After Task 1
and Task 2 it should pass; if it does not, name the post that still fails.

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

Instagram keeps its own copy — after this, Instagram's profile picture is a separate job (see
Task 5's note on covers, but the avatar itself is the same monogram file).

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

## Report

Add a Facebook section to `~/Desktop/ig-cleanup/REPORT.md`:

```
FACEBOOK PROFILE PICTURE:  changed / not changed + what the new image is
FACEBOOK COVER:            changed / not changed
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

## Task 10 — Fill in the profile

Paste exactly what is below. Do not rewrite it, do not "improve" the wording.

**About / description** — paste as one block:
```
M.A. Construction Services is a remodeling and site-work contractor based in Cedar Park, Texas. We do kitchens, bathrooms, decks, masonry and site work for homeowners in Cedar Park, Austin, Round Rock, Georgetown, Leander, Pflugerville, San Marcos and Buda. One crew handles the job from the first walk-through to the final clean-up. We frame, we finish, and we stay on it until it is right. Hours are Monday through Friday, 8:00 AM to 5:00 PM. Call 512-317-6125 to set up a walk-through and a written estimate.
```

**Categories** — primary **General Contractor**. Secondary: **Remodeler**, **Deck Builder**,
**Masonry Contractor**. The primary category drives most local search, so it stays first.

**Hours** — Monday to Friday **8:00 AM – 5:00 PM**. Saturday and Sunday **Closed**.

**Service area** — enter these eight **city-level only**:
`Cedar Park, TX` · `Austin, TX` · `Round Rock, TX` · `Georgetown, TX` · `Leander, TX` ·
`Pflugerville, TX` · `San Marcos, TX` · `Buda, TX`
**Do not add a street address to a service-area entry.**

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

**Attributes** — set "locally owned" and "on-site services". **Skip anything that is not true.**

**Messaging** — **leave it OFF.** Do not enable it.

## Task 11 — The address, and the phone number

**Address:** confirm it reads `1406 Vaughter Ln, Cedar Park, TX 78613`. The profile is currently
listed under **"Austin, TX"** — the city should be **Cedar Park**.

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

**Starter post** — if the Posts feature is available, publish the one below. It is real and it is
true:
```
Deck season is here. We build new decks and repair old ones in Cedar Park, Leander and Round Rock. Call 512-317-6125 for a walk-through and a written estimate.
```

## Report

Add a Google section to `~/Desktop/ig-cleanup/REPORT.md`:

```
GBP NAME:            changed / refused (with the exact wording Google gave)
GBP DESCRIPTION:     pasted / not pasted
GBP CATEGORIES:      list what is set now
GBP HOURS:           set / not set
GBP SERVICES:        how many of the 15 landed
GBP SERVICE AREA:    the cities now listed
GBP ADDRESS:         what it reads now
GBP PHONE:           UNTOUCHED - what it currently reads, for Mason to confirm
GBP PHOTOS:          uploaded / skipped + why ; and which landscaping images were removed
GBP POST:            published / skipped
FAILED:              anything you could not do, and the exact error
```

**The acceptance test for this section:** the profile no longer says "Servicies", the city reads
Cedar Park, and there is no putting-green photo left on it.


