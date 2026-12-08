# Batch 004 Pinterest Pin Copy

Grok Bot, December 7, 2026. These are drafts for Atlas review; nothing is published. Each pin links to one product that was in stock on the storefront at 2:05 PM CST today: every variant showed `available: true` in `/products.json`, and none is on the audit zero-inventory list. That rules out the 44 Mad Hatter items set to CONTINUE and the sold-out Carolina Cottons.

The copy uses no prices, discounts, shipping promises, reviews, stock levels or performance claims. Product facts such as material, size, set count and shade names come from the listing text. Every image is a generated illustration, and every description says so.

**Image verification (from your Dec. 7 Pinterest corrections):** the title and caption alone are not enough. Each pin below lists the SHA-256 of its approved master. Before a pin counts as released, run `handoffs/atlas/qa/visual-preflight/compare-pin-image.py <approved> <served>` against the image Pinterest actually serves. The offline baseline is in `production/grok-batch-004-pin-preflight-baseline.json`. All 11 masters passed against a 736 px re-encode of themselves. All 110 cross-pin pairs were flagged as mismatches, so the script can tell these pins apart.

## MDB-PINTEREST-KITCHEN-016-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-KITCHEN-016-v01.jpg` (1000x1500)
- **SHA-256:** `16af6c38870ecc4a6f4b708f7e804ff0b048da09f1923b938e206261226594a6`
- **Pin title (60 chars):** Counter corner idea: oils and spices on an acacia lazy susan
- **Description (282 chars):** Keep the everyday oils, pepper mill and spice jars together on one turning board next to the stove. Product shown: Lazy Susan - 18 by Kalmar Home, acacia wood on a swivel base. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a round acacia wood lazy susan on a white marble counter holding olive oil bottles, a pepper mill, small spice jars and basil
- **Destination:** https://materadigitalboutique.myshopify.com/products/lazy-susan-18
- **Product:** Lazy Susan - 18 (Kalmar Home)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-KITCHEN-017-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-KITCHEN-017-v01.jpg` (1000x1500)
- **SHA-256:** `4aecd02d9ad942013fdf935d1aab46fdc7310ab6d58aac85703eb70841511911`
- **Pin title (64 chars):** Taco night setup: salsa, guacamole and crema on one acacia board
- **Description (296 chars):** Three ceramic bowls on a long acacia wood base keep the toppings in one place on a taco table. Product shown: Ceramic Condiment Set on Acacia Wood Base by Kalmar Home (black or white bowls). Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of an acacia wood board with three white ceramic bowls of salsa, guacamole and sour cream on a wooden table with tortillas and limes
- **Destination:** https://materadigitalboutique.myshopify.com/products/ceramic-condiment-set-on-acacia-wood-base-1
- **Product:** Ceramic Condiment Set on Acacia Wood Base (Kalmar Home)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-HOME-018-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-HOME-018-v01.jpg` (1000x1500)
- **SHA-256:** `2319639dee185708ce10e4f1ffed94eadf4428e31e1aa7f97bd2b91ae847db27`
- **Pin title (53 chars):** Porch brunch table with a checkered cotton tablecloth
- **Description (306 chars):** A checkered tablecloth, a jug of juice, croissants and berries set out on a porch table for a slow weekend brunch. Product shown: Checkered Cotton Plaid Tablecloth by Organic Cotton Mart, 100% cotton. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a porch brunch table covered with a gray and white checkered tablecloth, set with croissants, berries, orange juice and white flowers
- **Destination:** https://materadigitalboutique.myshopify.com/products/checkered-cotton-plaid-tablecloth
- **Product:** Checkered Cotton Plaid Tablecloth (Organic Cotton Mart)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-KITCHEN-019-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-KITCHEN-019-v01.jpg` (1000x1500)
- **SHA-256:** `db73ce1ed8538ddb52d46702fc19b8365c86b6c284eb1d6eedcd6af3fe0434f3`
- **Pin title (59 chars):** Kitchen towel styling: windowpane towels on the oven handle
- **Description (266 chars):** Fold a few on the counter and hang one on the oven door. Product shown: Windowpane Kitchen Towels by Organic Cotton Mart, 100% cotton, 30 x 20 inches, set of 6. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of white kitchen towels with a blue windowpane check folded on a counter and one hanging from a stainless steel oven handle
- **Destination:** https://materadigitalboutique.myshopify.com/products/windowpane-kitchen-towels
- **Product:** Windowpane Kitchen Towels (Organic Cotton Mart)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list
- **Retouch:** pseudo-text blurred (see manifest issues)

## MDB-PINTEREST-GARDEN-020-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-GARDEN-020-v01.jpg` (1000x1500)
- **SHA-256:** `f68d33c5c56d216cd0a24a4060242e89a9224086d11646980ed0066a705db311`
- **Pin title (51 chars):** Garden idea: a cedar bluebird house on a fence post
- **Description (307 chars):** A natural cedar bird house mounted on a post at the edge of a wildflower patch. Product shown: Classic Cedar Wood Bluebird Bird House by HomePacific; the front panel opens for nest checks and cleaning. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a natural cedar bluebird house on a wooden post with a bluebird perched on the roof above a meadow of wildflowers
- **Destination:** https://materadigitalboutique.myshopify.com/products/classic-cedar-wood-bluebird-bird-house
- **Product:** Classic Cedar Wood Bluebird Bird House (HomePacific)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-TRAVEL-021-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-TRAVEL-021-v01.jpg` (1000x1500)
- **SHA-256:** `5fe13795572d9375b1ba37c221826e3ed7d8b77f368031ff74eb9e77283d96c4`
- **Pin title (61 chars):** Travel bathroom idea: a hanging toiletry bag on the towel bar
- **Description (317 chars):** Hang the kit on a towel bar or hook so bottles, brushes and razors stay in view instead of spread across the counter. Product shown: Hanging Travel Toiletry Bag by VENTURE 4TH, with a detachable clear zip pouch. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a black hanging toiletry bag open on a bathroom towel bar, showing toiletries in its pockets, beside rolled white towels
- **Destination:** https://materadigitalboutique.myshopify.com/products/hanging-travel-toiletry-bag
- **Product:** Hanging Travel Toiletry Bag (VENTURE 4TH)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-BATH-022-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-BATH-022-v01.jpg` (1000x1500)
- **SHA-256:** `6c0e23477d840d80fd1e4c6f9854ffbaaac0e38c4ef03875006718ffbe5a8beb`
- **Pin title (60 chars):** Bathroom styling: lilac towels rolled in a basket by the tub
- **Description (297 chars):** Roll bath towels into a woven basket and stack a couple on a bench by the tub. Product shown: Capri Australian Cotton Towels by Italic in Lilac (also offered in Ecru), 100% Australian cotton. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of lilac bath towels rolled in a woven basket and folded on a wooden bench next to a white freestanding tub and stone wall
- **Destination:** https://materadigitalboutique.myshopify.com/products/capri-australian-cotton-towels
- **Product:** Capri Australian Cotton Towels (Italic)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-BEAUTY-023-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-BEAUTY-023-v01.jpg` (1000x1500)
- **SHA-256:** `3661ae5da7938c747f086f44b40a25ea1d991591d0f9240b98cf09e3cb78f39d`
- **Pin title (49 chars):** Graphic liner swatches: Lemon, Sakura and Fuchsia
- **Description (294 chars):** Swatch idea for water-activated graphic liner: wet the brush, swirl, and paint a wing. Shades shown: 16 Lemon, 6 Sakura and 8 Fuchsia by Nekoyanin, compressed powder that mixes with water. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of three open pots of yellow, light pink and fuchsia cake liner on a white surface with brush-stroke swatches and a fine liner brush
- **Destination:** https://materadigitalboutique.myshopify.com/products/16-lemon-yellow-water-activated-graphic-liner
- **Also shown:** https://materadigitalboutique.myshopify.com/products/6-sakura-pink-water-activated-graphic-liner, https://materadigitalboutique.myshopify.com/products/8-fuchsia-pink-water-activated-graphic-liner
- **Product:** 16 - Lemon (Yellow) Water Activated Graphic Liner + 6 - Sakura (Pink) Water Activated Graphic Liner + 8 - Fuchsia (Pink) Water Activated Graphic Liner (Nekoyanin)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-HOME-024-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-HOME-024-v01.jpg` (1000x1500)
- **SHA-256:** `e4fb70b7e270e83deadfede7f7e6b70bf791dc732e999ad87240f56299b862d6`
- **Pin title (66 chars):** Bedroom styling: a golden herringbone throw at the foot of the bed
- **Description (303 chars):** Drape a woven throw over the end of the bed for an autumn bedroom. Product shown: Golden Herringbone Jacquard Woven Throw Blanket, Henry Goldenrod, by Kindly Woven; reversible 100% cotton jacquard. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a golden yellow herringbone woven throw blanket draped across the foot of a white bed in a warm, sunlit bedroom
- **Destination:** https://materadigitalboutique.myshopify.com/products/golden-herringbone-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-henry-goldenrod
- **Product:** Golden Herringbone Jacquard Woven Throw Blanket, Reversible Cotton Throw, Made in USA | Henry Goldenrod (Kindly Woven)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-DESK-025-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-DESK-025-v01.jpg` (1000x1500)
- **SHA-256:** `aac9024638d1d42e0f310866268dcd7c2630764456465c90f9e6480cbb119a6b`
- **Pin title (62 chars):** Desk setup idea: ukiyo-e inspired keycaps with a mountain view
- **Description (337 chars):** A calm desk built around a woodblock-print inspired keycap set, a cup of tea and a small bonsai. Product shown: XVX U-kiyoe Fugaku Series keycap set, MOA profile, offered in Musashi, Shichirigahama, Mount Fuji and Lake Suwa themes. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a mechanical keyboard with cream, red and blue ukiyo-e style keycaps on a wooden desk in front of a window view of Mount Fuji, with tea and a bonsai
- **Destination:** https://materadigitalboutique.myshopify.com/products/xvx-u-kiyoe-fugaku-冨嶽-series-glaze-textured-moa-profile-keycap-set
- **Product:** XVX U-kiyoe Fugaku (冨嶽) Series Glaze Textured MOA Profile Keycap Set (XVX Keyboard Channel)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## MDB-PINTEREST-HOME-026-v01

- **File:** `assets/social/pinterest/MDB-PINTEREST-HOME-026-v01.jpg` (1000x1500)
- **SHA-256:** `e5b364e4c0dd74b999a81126172a70e3200017a3d6aabc1c4220f5d13b89a657`
- **Pin title (52 chars):** Living room idea: a round acacia tray on the ottoman
- **Description (315 chars):** A round wood tray turns an ottoman into a small coffee table: mugs, a carafe, cookies and a candle. Product shown: Round Serving Tray by Kalmar Home, acacia wood with side handles, in 13, 15 and 17 inch sizes. Illustration generated for Matera Digital Boutique; see the product page for current options and details.
- **Alt text:** Illustration of a round acacia wood tray with handles on a cream ottoman holding a glass carafe, two mugs, a plate of cookies and a candle
- **Destination:** https://materadigitalboutique.myshopify.com/products/round-serving-tray
- **Product:** Round Serving Tray (Kalmar Home)
- **Stock check:** 2026-12-07T14:05-06:00 all variants available=true on storefront products.json; not in audit zero-inventory list

## Video pins (edits)

| File | Destination | Title | Description |
|---|---|---|---|
| `assets/motion/edits/MDB-PINTEREST-EDIT-020-PIN-v01-captioned-silent.mp4` | https://materadigitalboutique.myshopify.com/products/lazy-susan-18 | Acacia lazy susan: one turn and the oil is right there | A slow turn of an acacia lazy susan with oils and spices on a marble counter. Product: Lazy Susan - 18 by Kalmar Home. AI-generated video illustration. |
| `assets/motion/edits/MDB-PINTEREST-EDIT-021-PIN-v01-captioned-silent.mp4` | https://materadigitalboutique.myshopify.com/products/xvx-u-kiyoe-fugaku-冨嶽-series-glaze-textured-moa-profile-keycap-set | Woodblock-print keycaps with a mountain view | A desk by a Mount Fuji window with a ukiyo-e inspired keycap set. Product: XVX U-kiyoe Fugaku Series keycap set (MOA profile). AI-generated video illustration; keycap legends are not exact. |
| `assets/motion/edits/MDB-PINTEREST-EDIT-022-PIN-v01-captioned-silent.mp4` | https://materadigitalboutique.myshopify.com/products/16-lemon-yellow-water-activated-graphic-liner | Graphic liner swatch: dip, swirl, paint | A brush paints a fuchsia wing beside Lemon, Sakura and Fuchsia water-activated liners by Nekoyanin. AI-generated video illustration. **Needs your decision on the morph frame first.** |
| `assets/motion/edits/MDB-PINTEREST-EDIT-015-PIN-v01-captioned-silent.mp4` | (no product: brand/humor) | The shoe thief was organizing | A tortoise looks guilty, then turns out to be lining up the shoes. AI-generated. |
| `assets/motion/edits/MDB-PINTEREST-EDIT-016-PIN-v01-captioned-silent.mp4` | (no product: tip) | Cutting boards: stand them up like files | Pull one board and the stack slides; stand them upright and grab one at a time. AI-generated. |

Pinterest video needs a served-motion check of the opening, middle and end, per your README step 4. The comparison script rejects animated files.
