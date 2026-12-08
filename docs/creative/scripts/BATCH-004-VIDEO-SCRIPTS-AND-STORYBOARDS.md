# Batch 004: Video Scripts, Storyboards and Edit Decision Lists

Grok Bot, December 7, 2026. This is a draft for Atlas review; nothing here is published.

All delivered masters are silent. The raw generator files (`assets/motion/generated-video/MDB-*-v01.mp4`) still carry their AI-generated audio, which is not cleared and is for Atlas to review. There is no music.

Every timecode below is in seconds from the start of the delivered file. Storyboard strips (8 evenly spaced frames) are in `docs/creative/storyboards/`, and posters are in `posters/` next to each video.

## Part A: New concepts (4 genuine-motion videos, image-to-video from batch-004 stills)

### MDB-PINTEREST-KITCHEN-020-v01: "One turn" (Pinterest, product-inspired)

- **Source still:** pin P15, `MDB-PINTEREST-KITCHEN-016-v01`. The product is Lazy Susan - 18 by Kalmar Home, in stock today.
- **Masters:**
  - `*-1000x1500-silent.mp4`: Pinterest 2:3, a 1109x1664 center crop downscaled.
  - `*-1248x1664-silent.mp4`: native.
  - Captioned proofs for both. 10.04 s, 24 fps.
- **Why it works on Pinterest:** a calm, loopable product-in-use motion. It shows the turntable doing its one job with no claim attached.
- **Shot:** a locked-off three-quarter view of a marble counter. The acacia lazy susan rotates slowly, carrying oil bottles, a pepper mill, spice jars and basil past the camera.

| Time | Caption |
|---|---|
| 0.0–3.5 | One turn and the oil / is right there. |
| 3.5–7.0 | Spices, salt, a little basil. |
| 7.0–10.0 | Lazy susan, acacia wood. |

### MDB-X-KEYBOARD-021-v01: "Scenic typing" (X, product-inspired)

- **Source still:** pin P24, `MDB-PINTEREST-DESK-025-v01`. The product is the XVX U-kiyoe Fugaku keycap set, in stock.
- **Masters:** native 1248x1664 silent and captioned. The edits add a 1080x1080 X version and a 1000x1500 pin. 10.04 s.
- **Shot:** a slow push-in on a wooden desk by a window with a view of Mount Fuji: tea steam, a bonsai, then hands enter and type.
- **Caveat:** the keycap legends are generated, so they are not the real legends. Check the fingers frame by frame.

| Time | Caption |
|---|---|
| 0.0–4.0 | Tea, a mountain view / and a quiet keyboard. |
| 4.0–7.0 | Woodblock-print keycaps. |
| 7.0–10.0 | Typing, but scenic. |

### MDB-INSTAGRAM-BEAUTY-022-v01: "Dip, swirl, paint" (Instagram 4:5, product-inspired; Atlas decision needed)

- **Source still:** pin P22, `MDB-PINTEREST-BEAUTY-023-v01`. The products are Nekoyanin water-activated graphic liners 16 Lemon, 6 Sakura and 8 Fuchsia, in stock.
- **Master:** 1080x1350, a 1248x1560 crop downscaled. 10.04 s.
- **Shot:** an overhead view of three liner pots on white. A fine brush dips and swirls, then a fuchsia wing swatch appears.
- **Known artifact:** there is a ghost/morph frame mid-clip, and the wing appears all at once instead of being painted stroke by stroke. Do not present this as an application demo. Options: use it as a mood clip, use only the opening dip-and-swirl (0–4 s), or archive it.

| Time | Caption |
|---|---|
| 0.0–3.5 | Water-activated liner. |
| 3.5–7.0 | Dip, swirl, paint. |
| 7.0–10.0 | Lemon, Sakura, Fuchsia. |

### MDB-X-COMEDY-023-v01: "Race of the century" (X, brand humor, no product)

- **Source still:** X19, `MDB-X-COMEDY-019-v01`.
- **Master:** 1920x1080, a crop of the native 1920x1088 with no scaling. 10.04 s.
- **Why it is worth watching:** two "slow" contestants at a taped start line. The robot vacuum drifts off course while the tortoise plods straight ahead, so the joke lands without sound.
- **Shot:** low and wide on a wood floor with a blue tape line. The tortoise faces camera and the vacuum sits beside it. The vacuum wanders right and out of frame; the tortoise keeps coming.

| Time | Caption |
|---|---|
| 0.0–3.0 | The race of the century. |
| 3.0–6.5 | One competitor / has wandered off. |
| 6.5–10.0 | Slow and steady / keeps the lane. |

## Part B: Edits of existing footage (12 video edits and 2 GIFs)

Each edit ends with the standard end card: an ink field, Dez v02, "Matera Digital BOUTIQUE" and the store domain. Product edits put the product name on the end card. Every edit has a clean `-silent.mp4`, a `-captioned-silent.mp4`, an SRT in `assets/motion/edits/captions/` and a poster.

### Clean re-edits requested by Atlas and Brad's open decisions

| Edit | Source | EDL (source in to out) | Result |
|---|---|---|---|
| `MDB-INSTAGRAM-EDIT-010-CLEAN-v01` (720x1280, 6.5 s) | batch-002 `MDB-INSTAGRAM-ANIMAL-010-v01` | 3.0–7.9 → end card 1.6 s | The socks with generated "CRY" lettering appear at 0–2.5 s and 8.0–12 s; both are dropped. Finn searches and the socks are never shown. Captions: "Case 212: something is missing." / "Finn is on it." |
| `MDB-INSTAGRAM-EDIT-011-CLEAN-v01` (720x1280, 6.0 s) | batch-002 `MDB-INSTAGRAM-FASHION-011-v01` | 0–1.9 → freeze at 1.85 for 1.6 s → end card 2.5 s | The necklace appears on Margo from about 3.5 s and on the mirror strut (6–9.3 s); all of it is dropped. Only the window approach remains. The shop window shows generic jewelry busts in the background, which Atlas should glance at. Captions: "Margo spots the window display." / "Margo is just looking. Officially." |
| `MDB-TIKTOK-EDIT-019-DEGHOST-v01` (720x1280, 12.9 s) | batch-003 `MDB-TIKTOK-TRAVEL-019-v01` | 0–4.3 \| 4.34–7.1 \| 7.5–8.85 \| 9.25–12.0 → end card 1.6 s | Fixes the batch-003 ghosting with hard cuts. Dropped: the cross-dissolve at about 4.3 s, Dez's stretched morph jump-in (about 7.15–7.45 s) and the suitcase dissolve (about 8.87–9.2 s). Checked frame by frame at each cut; no double exposure remains. Captions: Margo packs light. / One gap left. / Dez volunteers. / Packed. Mostly. |

### Pinterest 2:3 video pins (1000x1500)

| Edit | Source | EDL | Notes |
|---|---|---|---|
| `MDB-PINTEREST-EDIT-020-PIN-v01` (12 s) | 020 | 0–10 (1109x1664 crop, downscale) → product card 2 s | Card line: LAZY SUSAN - 18 BY KALMAR HOME |
| `MDB-PINTEREST-EDIT-021-PIN-v01` (12 s) | 021 | 0–10 (same crop) → card 2 s | XVX U-KIYOE FUGAKU KEYCAPS |
| `MDB-PINTEREST-EDIT-022-PIN-v01` (12 s) | 022 | 0–10 (same crop) → card 2 s | NEKOYANIN GRAPHIC LINERS; inherits the 022 morph |
| `MDB-PINTEREST-EDIT-015-PIN-v01` (16 s) | batch-003 015 | 0–14 (1056x1584 crop at y=168, downscale) → card 2 s | The tortoise "shoe thief" |
| `MDB-PINTEREST-EDIT-016-PIN-v01` (14 s) | batch-003 016 | 0–12 (same crop) → card 2 s | Cutting-board reset tip |

### X versions

| Edit | Source | EDL | Notes |
|---|---|---|---|
| `MDB-X-EDIT-023-6S-v01` (1920x1080, 6 s) | 023 | 3.0–8.0 → card 1 s | Hook cut: the vacuum drifts away |
| `MDB-X-EDIT-015-1X1-v01` (1080x1080, 16 s) | batch-003 015 | 0–14 (1056x1056 crop at y=600, pad 12 px) → card 2 s | Native pixels, no scaling |
| `MDB-X-EDIT-017-6S-v01` (1080x1350, 6 s) | batch-003 017 | 9.0–14.0 (4:5 crop, downscale) → card 1 s | Payoff only: "New filing system: one leg." |
| `MDB-X-EDIT-021-1X1-v01` (1080x1080, 12 s) | 021 | 0–10 (1248x1248 crop at y=416, downscale) → card 2 s | Keyboard square |

### GIFs (360 px, 12 fps, palette)

- `MDB-X-TORTOISE-GIF-008-v01`: from 023, 2.0–6.0 s.
- `MDB-PINTEREST-LAZYSUSAN-GIF-009-v01`: from 020, 1.0–5.0 s.

## Part C: Still copy (new X concepts and 4:5 static ads)

| Asset | Caption (band) |
|---|---|
| `MDB-X-COMEDY-013-v01` Squeaks in the cart corral | Squeaks is on break. Please do not return him to the corral. |
| `MDB-X-COMEDY-014-v01` Finn asleep on the keyboard | Finn has been reviewing the case files since 9 a.m. |
| `MDB-X-COMEDY-015-v01` Nova and six loading monitors | Six monitors. Six progress bars. One noodle cup. |
| `MDB-X-COMEDY-016-v01` Dez v02 on a lazy susan | Dez tried the lazy susan once. Dez knows where everything is. Dez does not know where Dez is. |
| `MDB-X-COMEDY-017-v01` Margo with a map | Margo has the map. Margo is not asking for directions. |
| `MDB-X-COMEDY-018-v01` Heron mailroom | The mailroom is fully staffed. By one heron. |
| `MDB-X-COMEDY-019-v01` Tortoise vs robot vacuum | Lane 1: tortoise. Lane 2: robot vacuum. No bets taken. |

The four static ads (`assets/social/instagram/MDB-INSTAGRAM-AD-EDIT-0xx-v01.jpg`, 864x1080) are native 4:5 crops of pins P15, P18, P22 and P24. Each carries the pin headline, the product name and "Shop at materadigitalboutique.myshopify.com", with no price, offer or claim. They are not upscaled to 1080x1350. Paid placement needs Brad's approval.
