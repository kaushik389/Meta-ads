# Meta Ads tool mechanics (Meta Ads MCP / Marketing API) — learned the hard way

> For an operator driving the account through the Meta Ads MCP connector (or the Marketing API). If you work in
> Ads Manager by hand, the same rules apply; the field names just look different.

## Contents

- 1. Money and units
- 2. Draft → publish flow
- 3. Fields you cannot edit later
- 4. Building video ads
- 5. Uploading videos
- 6. Optimisation goals and promoted objects
- 7. Reading data
- 8. Errors seen and what they meant
- 9. Verification after every write
- 10. More mechanics from the operations log
  - 10.1 Creatives
  - 10.2 Targeting and optimisation
  - 10.3 Reading data
  - 10.4 Audiences
  - 10.5 A/B tests
  - 10.6 Agent infrastructure

---

## 1. Money and units
- Budgets and bids are integers in the **smallest currency unit**: ₹2,000/day = `200000` (paise).
- Read the ad account's currency offset once (100 for INR/USD; 1 for JPY etc.).
- Campaign budget (CBO) lives on the campaign; never also set an ad set budget under a CBO campaign.

## 2. Draft → publish flow
- New campaigns / ad sets / ads are created as **drafts** (status DRAFT / PAUSED). Nothing spends until published.
- Build the whole chain: campaign → ad set → ad(s); check `active_errors` after each create; fix with an update.
- Publish all of it in ONE call: activate on the campaign with `object_ids` = [campaign, ad set, every ad] and
  `publish_as_active = true` (only when the owner approved going live).
- Publishing is **asynchronous** ("PUBLISHING"). Verify with a live read (section 9); a draft disappearing is not proof.
- A **pause-only** update (`status: PAUSED`) goes live directly. Never call "activate/publish" after a pause — it can
  undo the pause or publish unrelated staged edits.
- Budget edits may come back as staged drafts (`is_draft: true`) → publish that object, then read it back.
- **Build drafts close to publish time.** A draft built hours earlier vanished when the connector re-authenticated;
  it had to be rebuilt late at night. If the owner already approved, publish immediately with a future start time.
- Before saying "draft ready", and again before publishing, read the draft back; if it is gone, rebuild from the saved spec.
- Keep the full spec of everything you build in a local file (so a rebuild takes minutes).

## 3. Fields you cannot edit later
- **Ad set `start_time`**: set it at creation (e.g. next 00:00 local time). Editing it after creation left one ad set
  "preparing" with 0 impressions for 5 hours; it had to be rebuilt.
- **Ad set conversion event / optimisation goal** after publishing (error 3260011): create a new ad set and switch.
- Changing either means: new ad set, new start time, switch at 00:00 (new on, old off at the same moment).

## 4. Building video ads
- A video creative needs a **thumbnail** (`image_url` from the video's `picture` field, or an image hash). Thumbnail
  URLs expire — fetch them fresh right before building.
- `picture` "p160x160" = a 9:16 reel; "s160x160" = a square feed video (handy to tell versions apart).
- **One ad per video, two formats inside it** (placement asset customisation), via an inline creative:
  - `object_story_spec`: `page_id`, `instagram_user_id` (copy it from a current live ad's creative if unsure).
  - `asset_feed_spec.videos`: feed version labelled `vfeed`, reel version labelled `vreel` (each with a thumbnail).
  - `bodies`, `titles`, `descriptions` (always set descriptions explicitly — Meta once auto-filled an old wrong price),
    `link_urls`, `call_to_action_types` (e.g. SIGN_UP), `ad_formats: ["SINGLE_VIDEO"]`, `optimization_type: "PLACEMENT"`.
  - `asset_customization_rules`: feed + profile feed + IG stream/explore → `vfeed` (priority 1); FB story + reels,
    IG story + reels, WhatsApp status → `vreel` (priority 2).
  - `url_tags`: your full UTM string (see `01-tracking-and-data-truth.md`).
- A **reel-only** video can use a plain `video_data` creative (message, title, link_description, call_to_action with
  link) — Meta crops it for feeds.
- Reusing an existing creative id across ads can fail; build an inline creative per ad.
- To move a proven ad into another ad set and keep its likes/comments, reuse the original post
  (`object_story_id`) — still a switch (old one off at the same 00:00).
- Never set an AI-disclosure flag on real human videos unless required.
- Advantage+ creative enhancements: decide once (many owners prefer them off for testimonials); be consistent.

## 5. Uploading videos
- From a public direct URL: upload media with `media_type: VIDEO` and a direct-download link. For Google Drive files
  shared "anyone with the link", `https://drive.usercontent.google.com/download?id=<FILE_ID>&export=download&confirm=t`
  worked (video ready in about a minute). Plain "drive.google.com/file/d/…/view" links do not.
- Poll the video status until `ready` before building the ad.
- Name uploads clearly: `<BATCH>_<Person/Angle>_<reel|feed>_<sheet row>` so duplicates are easy to spot later.
- Get the true length from the video (`length`), not from the editor's label. Lengths ≥ 86 s break the 85 s rule.
- Videos that live in another ad account cannot be copied across through the connector; re-upload the file.

## 6. Optimisation goals and promoted objects
- Purchase (volume): `optimization_goal: OFFSITE_CONVERSIONS`, `promoted_object: {pixel_id, custom_event_type: "PURCHASE"}`.
- Custom qualified event: `promoted_object: {pixel_id, custom_event_type: "OTHER", custom_event_str: "<EventName>"}`.
- Value: `optimization_goal: VALUE`, `promoted_object: {pixel_id, custom_event_type: "PURCHASE"}`.
- Hard age floor above 25 → `targeting_automation.advantage_audience = 0` (reason: hard age requirement).
- Placements: list `publisher_platforms` and each `*_positions` explicitly (section in
  `03-targeting-placements-exclusions.md`).
- Exclusions: `excluded_custom_audiences: [{id}, …]` — check each list belongs to this ad account.
- Attribution: 7-day click, explicit.

## 7. Reading data
- Spend per ad set per day: level adset, `time_range` + `time_increment: 1`. Per ad: level ad. Today: `date_preset: today`.
- Always read `effective_status` together with spend before proposing a pause (an ad proposed for pausing was
  already paused once — embarrassing and wasteful).
- Large results get saved to a file by the tool: parse them with a script, never paste them into chat.
- Spend for "yesterday" is final only after midnight in the account time zone.

## 8. Errors seen and what they meant
| Error | Meaning | Fix |
|---|---|---|
| 3260011 | Can't edit a published ad set's conversion event | New ad set + switch |
| 1885260 "content blocked by our security systems" | The Facebook Page was banned/restricted | Use the new page for all new ads |
| 1885252 "video not ready" (stale draft) | Video still processing when the draft was saved | Re-save the draft after the video is ready |
| "custom audience not available" | Exclusion list belongs to another ad account | Use only this account's lists |
| 3858492 on a detailed-targeting exclusion | Meta rejected that exclusion type | Report it; never work around it with inclusions |
| "tool is being gradually rolled out" | Feature not enabled for this account | Use the alternative path (e.g. upload by URL) |
| Worker/connector restart mid-call ("did not run") | The call may or may not have applied | Re-read state before retrying; never blind-retry a create |
| Activation throws INTERNAL on an ad in review | Transient | Fall back to a status update to ACTIVE, then verify |

## 9. Verification after every write
1. Read the object back (live state) with the fields you changed + `effective_status`.
2. For a launch: campaign ACTIVE, ad set ACTIVE/IN_PROCESS with the right `start_time`, every ad present
   (IN_PROCESS = in review is fine).
3. Next morning: confirm each new ad actually spent (Meta sometimes gives one ad nearly everything and another ₹0 —
   that is normal early on; report it, don't "fix" it by editing).
4. Log the change with its undo (see `templates/changes-log.csv`).
5. Re-scan for duplicates after every launch and report "Duplicates: 0".

## 10. More mechanics from the operations log

### 10.1 Creatives
- **Video creatives need a thumbnail:** pass `image_url` inside `video_data`, taken from `ads_get_ad_videos` with fields `["picture"]`.
- **Upload videos from a direct-download cloud URL** (`ads_creative_upload_media`) and wait until processing reads ready. If a file is too big for one path, use another.
- **Reusing a `creative_id` failed.** Use an inline `object_story_spec`. To copy an existing ad, read its body, title and CTA and rebuild it with the new video.
- **Read the video length** (`ads_get_ad_videos` length) for the 45–85 s rule.
- **Never set an AI-disclosure flag unless required.**
- **Set `url_tags` to `utm_placement={{site_source_name}}`.**

### 10.2 Targeting and optimisation
- **Custom-event optimisation:** `promoted_object {"pixel_id":"<PIXEL_ID>","custom_event_type":"OTHER","custom_event_str":"QualifiedPurchase"}`.
- **With Advantage+ audience on,** hard age bounds are limited to min ≤ 25 and max ≥ 65; narrower ranges become suggestions. For a hard 30–60 range, turn Advantage+ audience off **in a new ad set**.
- **Lookalikes and interests become suggestions** under Advantage+.
- **Known-good IDs** (the entrepreneurship interest, the small-business-owners behaviour) are worth saving in your rules file once you verify them.
- **Placements:** FB Feed + IG Feed + FB Reels had the best cost per purchase here (₹1,119–1,514 vs IG Reels ₹1,650). Default for open targeting: broad placements with junk placements off (`03-targeting-placements-exclusions.md` §5).

### 10.3 Reading data
- **Pass `include_additional_context=false`** to keep insight pulls small.
- **Verify fields with `ads_get_field_context`** before querying.
- Use `date_preset=today` for intraday numbers, and filter names with `CONTAIN` (e.g. "UGC").
- **Breakdown `publisher_platform`** gives spend per app.
- **Meta returns numbers in several shapes** (`"12.3"`, `{value, unit}`, action lists). Normalise them in code.
- **Save each complete day's ad-set pull locally** so the 3-day keep test has spend.
- **Dataset stats:** `ads_get_dataset_stats` with aggregation by event and event_source (or WEB_ONLY) avoids pair double counts. Hourly buckets are UTC−8.

### 10.4 Audiences
- **`ads_update_custom_audience` uploads:**
  - schema `["PHONE"]`, `["EMAIL"]` or `["PHONE","LOOKALIKE_VALUE"]` for value seeds;
  - SHA-256 hashed;
  - `customer_consent: true` as the owner confirmed;
  - operation ADD or REMOVE.
  - Results give received vs invalid. Membership updates take minutes to hours.
- **Lookalike names can't be renamed through the MCP** (they follow the seed). **Custom conversions can't be created through it.** At times it couldn't add customers either; use the browser procedure (`10-daily-operating-rhythm.md` §1.6).

### 10.5 A/B tests
- **`ads_experiment_check_eligibility` first.**
- One entity per cell, same level, same account.
- Dates as `YYYY-MM-DD`, starting tomorrow at the earliest.
- Run ≥ 7 days across a full sales cycle, with ≥ 3 results per cell.
- **Meta's winner uses its own KPI; your verdict uses backend quality.** Report both.
- **If the budget rule cuts one cell, cut the other by the same step.** Pausing a cell voids the test.

### 10.6 Agent infrastructure
- **Run Python with `-I`.** Scripts add their own library path. All data paths sit under one store variable.
- **One local change log CSV,** one row per change with the undo step. Summaries only go to the repo.
- **Sheets:**
  - Smart chips show only names, so grid-read chip runs and hyperlinks.
  - Write IDs with a leading apostrophe.
  - Extend conditional-format ranges as the sheet grows.
  - Expect the tool to refuse row deletes and writes to protected columns.
- **Network-proxied sessions:** give the payment gateway API key through the environment's secret store, never through chat or the repo. WordPress access uses a revocable application password, never the main admin password.
- **Keep secrets out of git.** History is permanent.
