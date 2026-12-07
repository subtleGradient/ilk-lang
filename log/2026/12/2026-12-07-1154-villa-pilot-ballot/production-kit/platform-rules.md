# Platform rules · TikTok, YouTube Shorts, Instagram Reels

Backstage reference for when Tom posts the pilots. Covers AI labels, running several accounts, parody that names real public figures, music, and the analytics each platform shows, mapped to [snapshots.tsv](../results/snapshots.tsv) (column meanings in [Pilot results](../results/README.md)).

**Method.** I fetched every source on **2026-12-07**. Web search wasn't used. YouTube Help came through with plain HTTP. TikTok Support and Instagram Help are rendered in JavaScript (Instagram returns HTTP 400 to a plain request), so I read those through headless Chromium. Quotes are verbatim where marked. **UNVERIFIED** means I couldn't find the point on an official page that day, so check it in-app before relying on it. Policies change, so re-check this sheet if it's more than a month old when you post.

## Sources (all fetched 2026-12-07)

| Key | Page | URL |
|---|---|---|
| TT-CG | TikTok Community Guidelines: Integrity and Authenticity ("Released August 25, 2026, Effective September 24, 2026") | https://www.tiktok.com/community-guidelines/en/integrity-authenticity |
| TT-AI | TikTok Support: About AI-generated content | https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content |
| TT-SND | TikTok Support: Sounds | https://support.tiktok.com/en/using-tiktok/creating-videos/sounds |
| TT-CML | TikTok Support: Commercial use of music on TikTok | https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/commercial-use-of-music-on-tiktok |
| TT-STU | TikTok Support: TikTok Studio | https://support.tiktok.com/en/using-tiktok/creating-videos/tiktok-studio |
| TT-AN1 | TikTok Support: How to use TikTok Analytics | https://www.tiktok.com/support/faq_detail?category=web_posts&id=7639468340976785941 |
| TT-AN2 | TikTok Support: How to view Analytics | https://www.tiktok.com/support/faq_detail?category=web_posts&id=7133539120697350658 |
| TT-AN3 | TikTok Support: Why "No data" or "N/A" appears in my Analytics | https://www.tiktok.com/support/faq_detail?category=web_posts&id=7133059126174702081 |
| TT-AN4 | TikTok Support: Analytics about my followers are not displayed | https://www.tiktok.com/support/faq_detail?id=7636670084747893268&category=web_posts |
| YT-AI | YouTube Help: Disclosing use of GenAI content | https://support.google.com/youtube/answer/14328491 |
| YT-IMP | YouTube Help: Impersonation policy | https://support.google.com/youtube/answer/2801947 |
| YT-HAR | YouTube Help: Harassment & cyberbullying policies | https://support.google.com/youtube/answer/2802268 |
| YT-EDSA | YouTube Help: How YouTube evaluates EDSA content | https://support.google.com/youtube/answer/6345162 |
| YT-MIS | YouTube Help: Misinformation policies | https://support.google.com/youtube/answer/10834785 |
| YT-SPAM | YouTube Help: Spam Policy | https://support.google.com/youtube/answer/2801973 |
| YT-CH | YouTube Help: Create a YouTube channel | https://support.google.com/youtube/answer/1646861 |
| YT-LIB | YouTube Help: Use music and sound effects from the Audio Library | https://support.google.com/youtube/answer/3376882 |
| YT-SH | YouTube Help: Get started creating YouTube Shorts (includes "Changes to Shorts views count") | https://support.google.com/youtube/answer/10059070 |
| YT-INS | YouTube Help: Get started with YouTube Insights | https://support.google.com/youtube/answer/9002587 |
| YT-CON | YouTube Help: Content tab (reach and engagement), with the metric glossary | https://support.google.com/youtube/answer/12220281 |
| YT-ENG | YouTube Help: Understand your YouTube engagement | https://support.google.com/youtube/answer/9313698 |
| YT-RET | YouTube Help: Measure key moments for audience retention | https://support.google.com/youtube/answer/9314415 |
| IG-AI | Instagram Help: Label AI content on Instagram (iPhone version) | https://help.instagram.com/761121959519495/?cms_platform=iphone-app |
| IG-INS | Instagram Help: About Instagram insights | https://help.instagram.com/788388387972460 |
| IG-REEL | Instagram Help: View insights on your Instagram reels | https://help.instagram.com/202865988324236 |
| IG-MUS | Instagram Help: Access to the licensed music library on Instagram | https://help.instagram.com/402084904469945 |
| IG-ACC | Instagram Help: Adding Accounts (topic page) | https://help.instagram.com/589697191199472 |
| META-MIS | Meta Transparency Center: Misinformation (covers AI disclosure and manipulated media) | https://transparency.meta.com/policies/community-standards/manipulated-media/ (renders as "Misinformation") |
| META-AID | Meta Transparency Center: Authentic Identity Representation | https://transparency.meta.com/policies/community-standards/authentic-identity-representation/ |
| META-ACC | Meta Transparency Center: Account Integrity | https://transparency.meta.com/policies/community-standards/account-integrity/ |

## 1 · AI-generated or synthetic video

The pilots are photoreal image-to-video (see the style prefix in [Loose Board production kit](loose-board.md)), so **all three platforms require a label**. Set the label on every post.

| | Rule | How to label | If you don't |
|---|---|---|---|
| **TikTok** | "We require creators to label AI-generated or significantly edited content that shows realistic-looking scenes or people." Artistic styles such as anime and generic text-to-speech voices don't need disclosure. [TT-CG] | Turn on the **AI-generated content** setting under More options before posting, or add "your own clear caption, sticker, or watermark". [TT-CG, TT-AI] Uploads with C2PA Content Credentials may be auto-labeled, and "you won't be able to remove the label". [TT-AI] | "Unlabeled content may be removed, restricted, or labeled by our team." [TT-CG] Turning the setting on "won't affect the distribution of your video" as long as the video doesn't break the Community Guidelines. [TT-AI] |
| **YouTube Shorts** | Disclosure is required for content that "Generates a realistic scene that didn't actually occur", "Makes a real person appear to say or do something they didn't do", or "Creates music that's the main focus of the video". Using AI only for the script, outline or captions doesn't require disclosure. [YT-AI] | In YouTube Studio during upload: Attributes → **"AI use" → Yes**. Content with C2PA metadata, or content YouTube detects as AI, may be labeled automatically, and the C2PA label can't be changed. [YT-AI] | Creators who consistently don't disclose may get a label applied manually or "penalties … including removal of content or suspension from the YouTube Partner Program". "Disclosing AI content alone won't limit a video's audience." [YT-AI] |
| **Instagram Reels** | "Meta requires you to label content you share that has a photorealistic image or video, or realistic-sounding audio that has been digitally created or materially edited using AI." An AI-generated song also needs a label. [IG-AI, META-MIS] | When posting, turn on the **Add AI label** toggle. Content carrying industry-standard AI signals is labeled automatically. [IG-AI] | Unlabeled required content "becomes ineligible for recommendations", meaning it won't appear in Reels or Feed recommendations. If you consistently don't label, "your profile may also become ineligible". [IG-AI] |

**Effect on the experiment.** On Instagram, a missing label takes the post out of recommendations, which would damage the reach data. TikTok and YouTube say a label alone doesn't reduce distribution, but whether the label changes viewer behavior (starts, completions) is **UNVERIFIED** either way. Label every post on every platform so the condition stays the same across pilots.

## 2 · Running several accounts as one person

| | What's allowed | Where it stops |
|---|---|---|
| **TikTok** | "You can have multiple accounts—for example, for fan content or creative expression—but not to deceive others or break the rules." [TT-CG] | Spam includes "Using automation to run many accounts or send repetitive content". Circumvention includes "Spreading violative content across multiple accounts" and using another account to avoid a restriction or ban. Penalties include banning "additional or new accounts you create". [TT-CG] The maximum number of accounts per device or person is **UNVERIFIED**. |
| **YouTube** | One Google Account can run a personal channel plus Brand Account channels ("Create a channel with a business or other name"). [YT-CH] | The Spam Policy covers "coordinated networks of channels". "While testing out new creation tools or posting a few variations of a video is ok, we don't allow use of these tools to flood our platform with repetitive content." Sub-for-sub schemes are named as engagement manipulation. [YT-SPAM] The maximum number of channels per account is **UNVERIFIED**. |
| **Instagram** | "You can add multiple accounts to your Instagram app to easily switch between them." [IG-ACC, topic summary] Meta's one-account and real-name rules are written for **Facebook only** ("Create or maintain multiple Facebook accounts"). [META-AID] | No account may be "created or used to deceive others". Meta may disable accounts "Owned by the same person or entity as an account that has been disabled", or accounts showing "Coordination within a network of accounts … that persistently or egregiously violate our policies". [META-AID, META-ACC] The in-app account limit (often quoted as 5) is **UNVERIFIED**. |

**For the pilots:** separate accounts for separate shows or styles are allowed everywhere. Don't cross-promote between them with bots, scripts or engagement swaps, and don't repost the same cut across many of your own accounts at once (that falls under the YouTube "flood" and TikTok "repetitive content" wording). If one account gets restricted, don't move the same post to another account. Pilot season already says to compare within a feed first ([Pilot season](../../2026-12-07-1125-particle-villa-gag-derby/pilot-season.md)).

## 3 · Parody or satire that names real public figures

| | Allowed | Not allowed (labels don't fix this) |
|---|---|---|
| **TikTok** | In the AIGC section: "Humor or art, such as a spoof, meme, or TikTok dance". Public figures are defined as adults 18+ "with a significant public role". [TT-CG] | AIGC that shows "A public figure being degraded, harassed, or linked to criminal behavior", "A public figure taking political stances, supporting products, or commenting on public issues they haven't actually addressed", or "A political endorsement or condemnation that never happened". Also banned: AI likeness of private adults without consent, and any likeness of under-18s. [TT-CG, TT-AI] Parody accounts that pretend to be someone must say "fan or parody account in the display name". [TT-CG] |
| **YouTube** | Harassment exception for "Scripted performances: Insults made in the context of an artistic medium such as scripted satire, stand up comedy", which is "not a pass to harass someone". [YT-HAR] Satire context helps an EDSA exception, and the context must be in the video or audio itself, not only in comments. [YT-EDSA] Privacy removal requests consider "whether the material is parody or satire, or whether it features public officials or well-known individuals". [YT-IMP] | Not allowed: "Using AI to make it look like a famous person is willfully participating in your video or endorsing a product", or passing off an AI voice and fake speech as real. [YT-IMP] Technically manipulated content that "may pose a serious risk of egregious harm" is also banned. [YT-MIS] A realistic depiction of a real person doing something they didn't do must be disclosed, for example "Depicting a public figure stealing something they did not steal". [YT-AI] |
| **Instagram / Meta** | "We allow accounts dedicated to fan sentiment, humor, parody, satire…". The account must make "its unofficial status abundantly clear at minimum in the account name". [META-AID] Meta reduces the reach of humorous or satirical misinformation but doesn't remove it outright. [META-MIS] | Impersonation by "Using their image(s), name, or likeness with the aim to deceive others". [META-AID] Photoreal digitally altered content with "a particularly high risk of materially deceiving the public on a matter of public importance" may get an informative label. [META-MIS] |

**For the pilots:** naming a real public figure in dialogue as an obvious joke is the lowest-risk case. The red lines are a realistic AI face or voice of a real person, an implied endorsement, linking them to a crime, or a political stance they never took. If a pilot needs any of those, rewrite it or ask Tom first. These pilots are original, so never imitate a real creator's channel branding (both YT-IMP and TT-CG list this).

## 4 · Music

| | Rule |
|---|---|
| **TikTok** | "If you have a Business Account, you cannot use music on TikTok that's not licensed for commercial use." [TT-SND] For content that promotes a brand, product or service, use the **Commercial Music Library**. Using music outside the CML requires agreeing to the Music Usage Confirmation. [TT-CML] Content that violates IP rights isn't allowed, and reused content without creative edits is ineligible for the For You feed. [TT-CG] |
| **YouTube** | Audio Library tracks "are copyright-safe" and "won't be claimed by a rights holder through the Content ID system". Creative Commons tracks need attribution in the description. "YouTube is not responsible for issues that arise from 'royalty-free' music … from … other music libraries." [YT-LIB] AI-generated music that is the main focus of the video must be disclosed. [YT-AI] Shorts-specific rules for claimed music (blocking, length limits) are **UNVERIFIED**. |
| **Instagram** | The licensed library is "intended for personal, non-commercial use", and "certain business accounts and certain types of posts do not have access". Meta Sound Collection: "over 14,000 songs and sounds which are entirely royalty free", usable commercially. [IG-MUS] An AI-generated song needs an AI label. [IG-AI] |

**For the pilots:** the Loose Board kit specifies "No score, no narrator", with sound effects and room tone only ([§3](loose-board.md)). That's the safest setup on all three platforms. If a cut needs music, use each platform's own cleared library (CML, Audio Library, Sound Collection). Never use a commercial track: a claim or mute on one platform would break the comparison across feeds.

## 5 · Analytics, thresholds and the snapshots.tsv mapping

### Access and thresholds

| | Who gets analytics | Thresholds and delays |
|---|---|---|
| **TikTok** | Open via Profile → ☰ → **TikTok Studio** → Analytics, or on the web at tiktok.com/analytics (Business: tiktok.com/business-suite/analytics). "Analytics option not visible: This feature is currently not available to everyone." [TT-AN1, TT-AN2] Some TikTok Studio features require age 18+. [TT-STU] | **You must turn Analytics on before posting.** "The Analytics data will only be generated for posted videos after you apply for the Analytics." It's turned on from the mobile app, and you need at least one public video first. [TT-AN2, TT-AN3] Data uses UTC and takes "about 1-2 days to update". [TT-AN3] Fuller viewer insights unlock "once you have 100 followers". [TT-AN4] Account-age minimums are **UNVERIFIED** (none stated). |
| **YouTube** | YouTube Studio → **Insights** (renamed from Analytics) → Content → the Short → Insights. [YT-INS] | Retention data "typically takes 1–2 days to process". Key-moment highlights need a video "at least 60 seconds long" with "at least 100 views", so a 25 s Short won't get them. [YT-RET] Whether the retention curve itself appears for 25 s Shorts is **UNVERIFIED**. Account-age minimums are **UNVERIFIED** (none stated). |
| **Instagram** | Requires "a public (personal or professional) account". Open the Reels tab → the reel → **View insights**. [IG-REEL] | Reels insights last two years after posting. [IG-REEL] The account-level window is the past 90 days. Demographics need more than 100 accounts reached or engaged, and follower trends need at least 100 followers. [IG-INS] "Views" is "being gradually introduced and may not be available to you yet". [IG-INS] Account-age minimums are **UNVERIFIED** (none stated). |

**Effect on the 24h snapshot:** TikTok and YouTube both say data takes 1–2 days. A `24h` row may be incomplete. Leave a field blank rather than writing 0 when a metric hasn't appeared yet (per [Pilot results](../results/README.md)), and add a note.

### Column mapping

Write each metric's platform label next to the post, as the README asks. "Same column" doesn't mean "same definition".

| snapshots.tsv | TikTok | YouTube Shorts | Instagram Reels |
|---|---|---|---|
| `reach` | **UNVERIFIED.** TikTok Studio has a per-video "Viewers" section ("Key metrics, demographics, and activity times of your viewers") [TT-STU], but the metric names inside it weren't on any page I could fetch. Record the label the app shows (e.g. unique viewers) | **Unique viewers**: "Estimated number of viewers … based on engaged views". This counts post-swipe viewers, not everyone shown the Short. **Unique reach** ("individual people who saw your video") is the alternative. Pick one per feed and keep it. [YT-CON] | **Viewers**: "unique accounts that have seen your reel on screen at least once, whether or not your reel was played". This is the closest match to true reach. [IG-REEL] |
| `starts` | **UNVERIFIED** (probably the "views" count). TikTok Studio lists views and likes [TT-STU], but no help page defined a view | **Views**: "the number of times a Short starts to play or replay, with no minimum watch time" (since 2025-03-31). [YT-SH, YT-ENG] This includes replays. **Engaged views** ("stayed to watch past the initial seconds, not including any loops") is the stricter count. [YT-CON] | **Views**: "the number of times your reel starts to play or replay". This includes replays. [IG-REEL] |
| `completions` | **UNVERIFIED.** No help page I could fetch defines a "watched full video" metric. Fill it only if the app shows a count, or a percentage you can multiply out (note the derivation) | **Not exposed as a count on any fetched page.** **Average percentage viewed** and **Stayed to watch %** exist [YT-CON], but neither is a completion count. Leave blank | **Not exposed on any fetched page.** Leave blank |
| `avg_watch_s` | **UNVERIFIED** (average watch time is probably shown, but not confirmed) | **Average view duration**: "Average minutes watched among those who stayed to watch … calculated from engaged views". The denominator is engaged views, not Views. [YT-CON] | **Average watch time** = watch time ÷ *initial* views (first play in a session). This is the closest match to "per start". [IG-REEL] |
| `shares` | **Partly verified.** TikTok Studio's Posts tab shows "likes, shares, and views" [TT-STU] | **UNVERIFIED** on the fetched pages | **Partly verified**: shares are inside **Interactions** ("likes, comments, saves and shares") [IG-INS]. A separate per-reel shares line isn't confirmed |
| `saves` | **UNVERIFIED** | **UNVERIFIED**. No Shorts "saves" metric appeared on the fetched pages. Leave blank unless the app shows one | **Partly verified**: inside Interactions, as with shares [IG-INS] |
| `follows` | **UNVERIFIED** per post. The account-level Followers section exists [TT-STU] | **Subscribers** on the Shorts key-metrics card ("views, likes, and subscribers"), and subscribers gained per content type [YT-CON] | **Follows**: "how many accounts started following you as a result of viewing your reel" [IG-REEL] |
| `comments` | Public comment count on the post, plus "Comment insights" in the Engagement section [TT-STU] | Comments are a filterable metric ("views, likes, and comments") [YT-CON], and the public count is on the Short | Inside Interactions [IG-INS]. The public count is on the reel |

**Comparability warnings for `results.py` output:**
- Completion rate (`completions/starts`) will mostly be missing. YouTube and Instagram don't report completion counts on the pages I could check, and the TikTok equivalent is unconfirmed.
- YouTube `avg_watch_s` averages over **engaged** views, while Instagram averages over **initial** views. Neither matches "weighted by starts" exactly. Compare within a single feed only.
- YouTube and Instagram `starts` include replays, so loops inflate them. Short, loopable cuts will show more views than people.

## Open items (UNVERIFIED, check in-app before the first post)

1. TikTok per-video metric names and definitions (views, average watch time, watched-full-video %, reach/viewers, saves, new followers). TikTok's help pages I reached describe only the sections.
2. The YouTube Shorts per-Short shares metric, any saves metric, and whether a retention curve appears for videos under 60 s.
3. Separate per-reel shares and saves lines on Instagram (confirmed only as parts of Interactions).
4. Account or channel count limits on all three platforms, and any account-age gate on analytics.
5. YouTube Shorts rules for Content ID-claimed music.
