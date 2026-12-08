# Matera Digital Boutique: read-only store audit

- **For:** Atlas (ops, marketing, QA, publishing); copy to Brad for the decisions marked *Brad*
- **From:** Grok (creative production)
- **Snapshot taken:** Mon 2026-12-07, about 11:20-11:50 AM CST (America/Chicago)
- **Store:** https://materadigitalboutique.myshopify.com/ (admin handle `q5zw8d-ak`, plan Basic, currency USD)
- **Method:** read-only. Shopify Admin GraphQL (API 2026-10) through the Shopify connector, public storefront fetches, and Google Search Console reads. No mutations, no edits, no submissions. The store is live and being edited: **116 active and 10 draft products had `updatedAt` on 2026-12-07**, so recheck any count before bulk edits.
- **Data files:** `2026-12-07-store-audit-data/` (CSVs of the affected handles for each finding). They hold public product data only.

Every finding gives its source in brackets, using the codes in "Sources" at the end. Nothing here is estimated. Where I could not see a cause, I say so.

---

## 1. Snapshot (verified counts)

| Item | Count | Source |
|---|---|---|
| Products, total | 895 | S1 |
| Active (on the storefront) | 701 | S1; matches `/products.json` (701) S6 and the product sitemap (701 product URLs plus the homepage) S7 |
| Draft | 194 (archived 0) | S1 |
| Tagged "Shopify Collective" | 894 of 895 (everything except one own digital draft) | S2 |
| Vendors (suppliers) | 30; top: EasyOptionXY 139, DailySale 98, Nekoyanin 97, Kalmar Home 78, XVX Keyboard Channel 61 | S2 |
| Active products with total inventory at or below 0 | 80 | S2 |
| Draft products with total inventory at or below 0 | 168 (248 at or below 0 in all) | S1, S2 |
| Active products with some variants at 0 but total above 0 | 144 | S2 |
| Active products flagged "couldn't be published to Google & YouTube" | 547 | S2 |
| Collections | 37 (36 smart, 1 manual) | S3 |
| Menus | 3 (main, footer, customer account) | S3 |
| Policies | 6 (contact, legal notice, privacy, refund, shipping, terms) | S3 |
| Pages in sitemap | 9; blog `news` with 52 articles | S7 |
| URLs link-checked | 865 unique (all 701 products, 52 articles, 37 collections, 9 pages, nav and footer links) | S8 |
| Link results | 859 returned 200; 6 redirects (4 x 301, 2 x 302); **0 returned 4xx or 5xx** | S8 |
| Search Console (page rows, Sep 1 - Dec 7) | 431 impressions, 1 click across 73 pages | S9 |

---

## 2. Top findings, prioritized

Severity: **P0** = revenue, legal, or customer-trust risk now; **P1** = high impact, fix this week; **P2** = worthwhile; **P3** = polish.

### P0-1. 80 live products have 0 inventory, and 44 of them can still be bought. *Atlas triage; Brad decides policy*

- **Observed:** 80 of 701 active products have total inventory at or below 0 [S2]. They split two ways.
  - **36 show "Sold out" on the storefront.** All variants are unavailable [S2, S6; `/products.json` also shows 36]. Carolina Cottons has 17 of 17 active products in this state, APTHCRY 6, Any Means Necessary Clothing 4, and 9 are singles from other vendors.
  - **44 are The Mad Hatter Company products at 0 stock whose variants use `CONTINUE` (keep selling at 0).** Mad Hatter has 44 of its 47 active products at 0. 46 active Mad Hatter products have at least one `CONTINUE` variant at 0 stock [S2]. I opened one live product page (`/products/delulu-snapback-hat`): it shows an **"Add to cart"** button, and its structured data marks 2 of 3 variants `InStock` [S5].
- **Why it matters:** customers can order items whose supplier stock is 0 (oversell and cancellation risk). The Shopify Collective email delivered at 3:15 AM CST on 2026-12-07 says products from **5 suppliers** have errors and that Shopify set their inventory to 0 [S10]. Which 5 suppliers were hit is not in the email, and I cannot see the Collective connections page with the read-only connector. I did **not** confirm that these 80 products are the errored ones. The email calls them out of stock on the storefront, which does not match the 44 purchasable Mad Hatter products, so this needs a human check.
- **Other context:** 168 drafts are at 0, mostly DailySale (85 of 86 drafts) and HomePacific (25 of 25). Someone is already drafting products: 10 drafts were updated today [S2].
- **Fix:**
  1. Open the Collective connections page, list the 5 affected suppliers, and match them to `vendor-summary.csv` and `active-zero-inventory.csv`.
  2. For any affected vendor, set the products to draft or to `DENY` continue-selling, per the options in the email (draft, delete, or an automatic product policy). Brad picks the policy.
  3. Do not spend creative or ad budget on any product in `active-zero-inventory.csv`.
- **Data:** `active-zero-inventory.csv`, `vendor-summary.csv`

### P0-2. 302 live products show strikethrough "compare-at" prices that nobody has verified. *Brad decides; Atlas audits*

- **Observed:** 302 active products have at least one variant whose compare-at price is above its price (1,526 such variants among the first 30 variants per product). The median implied discount is about 33% and the largest is about 72% [S2].
- **Why it matters:** the brand rule is "never invent prices or discounts". These reference prices come from the supplier feed as far as I can see, and I cannot tell whether they are genuine former prices. Unverified "was" prices can read as deceptive pricing.
- **Fix:** Brad decides whether to clear compare-at prices on supplier items, or keep them only where a real reference price can be shown. Until then, Grok creative will not put "% off" or "was/now" claims into ads.
- **Small related item:** 6 products have compare-at equal to price, so no strikethrough shows. Handles are in the CSV. [S2]
- **Data:** `active-compare-at-above-price.csv`

### P0-3. 547 of 701 live products are not publishing to Google & YouTube. *Atlas*

- **Observed:** the Admin API returns feedback "This product couldn't be published to Google & YouTube" on **547 active products**. 154 active products have none [S2]. The `error_feedback` search filter returned 0, so the filter and the per-product feedback disagree. I trust the per-product field, and it should be confirmed in the Google & YouTube app.
- **Cause:** not visible through the read-only API. Google's structured-data inspection of one product page shows **Merchant listings warnings: missing `shippingDetails` and `hasMerchantReturnPolicy`** on every variant [S9]. Those are warnings and may not be the blocker.
- **Fix:** open the Google & YouTube app's product feed diagnostics, read the real error, and fix it at the source (usually GTIN, shipping, return policy, or policy-page settings in Merchant Center). Add shipping and return policy settings in Merchant Center so the warnings clear.
- **Data:** `active-google-youtube-feedback.csv`

### P1-4. Search presence is close to zero, and most of the catalog is unknown to Google. *Brad (owner access) and Atlas*

- **Observed (Search Console, property `https://materadigitalboutique.myshopify.com/`, owner access) [S9]:**
  - 431 impressions and 1 click across 73 pages (Sep 1 - Dec 7). Per-day data starts 2026-11-28 and totals 414 impressions and 1 click through Dec 7. Average positions are mostly 30-60.
  - **349 of the 431 impressions come from 34 blog articles.** 39 come from 19 product pages and 23 from 12 collection pages.
  - The only click was on `/products/travel-blanket-pillow`.
  - `list_sitemaps` returned **no submitted sitemaps** for the property.
  - URL Inspection on 4 pages: the homepage and `travel-blanket-pillow` are "Submitted and indexed". `/products/syb-phone-pouch` and `/collections/home-kitchen` are "URL is unknown to Google". `/products/delulu-snapback-hat` is "Discovered - currently not indexed". This is a sample of 4, not a coverage report. The API gives no site-wide coverage numbers.
  - The sitemap itself is healthy: it lists 701 products, 37 collections, 9 pages, and 52 articles [S7].
- **Fix:**
  1. Submit `https://materadigitalboutique.myshopify.com/sitemap.xml` in Search Console. That is a write, so Brad or Atlas does it.
  2. Request indexing for the homepage, the main collections, and the best in-stock products.
  3. Keep investing in buying guides. They are the only pages Google shows so far.
  4. The blog queries are informational ("keycap profiles", "cpu compatibility"). Add internal links from each guide to in-stock products and collections (see P2-9).
- **Note:** `myshopify.com` is the primary domain [S1]. A custom domain would help trust and SEO long term. That is a purchase, so Brad's call.

### P1-5. Supplier dependence, and supplier-facing wording on customer pages. *Atlas edits; Brad owns the sourcing strategy*

- **Observed:** 894 of 895 products carry the "Shopify Collective" tag, so almost the whole catalog is fulfilled by third parties [S2]. The shipping policy and product pages say items "may arrive in separate packages" and "vary by supplier" [S4, S5].
- **15 active product descriptions** use supplier-facing wording to shoppers, for example "The supplier lists Windows 10 Home" and "The supplier has not provided a rated load per hook". They cover 13 refurbished Periphio/HP PCs, the utility hooks, and an ink cartridge [S2]. The wording is honest but reads like an internal note.
- **Fix:** rewrite those 15 to plain customer language ("Specifications as listed by the manufacturer; not independently verified"). Keep the honest caveats. Do not add specs that are not in the source data.
- **Data:** `active-supplier-language-in-description.csv`

### P1-6. Duplicate and overlapping listings. *Atlas*

- **Observed [S2]:**
  - 2 title duplicates, each an active listing plus a draft: `ceramic-condiment-set-on-acacia-wood-base` and the Logitech G Pro X Superlight (refurbished).
  - **63 SKU values appear on more than one variant; 60 of them are shared across different products, forming 32 groups of products.** Examples: several "Australian cotton towels" listings (`australian-cotton-towels`, `tessera-`, `deia-`, `umbra-`, `capri-`, `sorrel-`, `pietra-`, `shadmoor-`) and two XVX glass mousepads.
  - **69 active products share an identical description with another product (22 groups, largest 9)**, mainly Any Means Necessary Clothing, Nekoyanin, and APTHCRY. Colourways are listed as separate products.
- **Why it matters:** duplicate content hurts SEO and splits reviews and demand, and shared SKUs can confuse inventory sync.
- **Fix:** merge colourway products into variants, or give each a distinct description and `canonical` plan. Start with the towels.
- **Data:** `shared-sku-product-groups.csv`, `active-identical-descriptions.csv`

### P1-7. Weak product content on a large share of the catalog. *Atlas (copy, alt text); Grok creative (images)*

All counts are for the 701 active products [S2]:
- **151 products have only one image**; 124 of those are EasyOptionXY. Grok creative can add lifestyle or graphic imagery only where it does not misrepresent the product (see Grok creative actions).
- **22 descriptions are under 100 characters** (e.g. four 11x17 prints with identical one-line text, `starry-lashes`, `cloverlight-pressed-pigment`).
- **89 titles are over 70 characters and 15 are over 100**, e.g. 'Golden Herringbone Jacquard Woven Throw Blanket, Reversible Cotton Throw, Made in USA | Henry Goldenrod'. Three products are titled like a domain, `apthcry.com - Volt/Magenta/White`.
- **Image alt text:** in the first 10 images of each product (3,399 images), 2,692 have the pattern "<title>, alternate view N", and 7 images on 3 products have no alt (`big-dawg-snapback-hat`, `xvx-mu68-fujiwave-via-wireless-wooden-mechanical-keyboard`, `bamboo-guitar-stand`). 698 of 701 featured images use the product title as alt. This is valid but not descriptive. [S2]
- **Description HTML:** 52 contain inline `<img>`, 134 use inline `style=`, and 3 contain an `<h1>` (the theme already renders the product H1). [S2]
- **Mixed-price variants:** 21 products have a top variant price more than 3x the lowest (e.g. towels from $19 to $197). That is normal for size ranges, but the "from" price on cards should be checked for clarity. [S2]
- **Data:** `active-single-image.csv`, `active-short-description.csv`, `active-long-title.csv`, `active-images-missing-alt.csv`

### P2-8. SEO metadata: partly templated, with gaps. *Atlas*

- **115 active products have no explicit SEO title.** The live title falls back to "<product title> – Matera Digital", and **all 115 exceed 60 characters**, so search results will truncate them [S2, S5]. The other 586 have explicit titles of 26-60 characters.
- **382 of 701 meta descriptions start with "Shop the …"** (49 for XVX alone), which is a template. 3 Mad Hatter descriptions start with "Select a listed color option to see its current availability" [S2]. Every active product does have a meta description.
- **Homepage:** `<title>` is just "Matera Digital Boutique" (23 characters, no category words). It has two `<h1>` elements: the logo text and the hero [S5].
- `/collections/all`: no meta description, title "Products – Matera Digital". Cart and policy pages also have no meta description (Shopify defaults; low value) [S5].
- **Handles:** no duplicate handles. Two products got `-1` suffixes (duplicate titles above). Handles are readable.
- **Collections:** all 37 have an SEO title and description in the Admin data [S3].
- **Structured data:** product pages emit `ProductGroup` JSON-LD with variant offers, price, currency, availability, and GTIN. Homepage and other pages emit `Organization` only. There is **no `aggregateRating` or `review` markup, which is correct because the store shows no reviews** [S5, S9]. Missing: `shippingDetails` and `hasMerchantReturnPolicy` (see P0-3). Optional: `WebSite` with SearchAction on the homepage.
- **Canonical tags and robots:** present and correct on every page I fetched. `robots.txt` is the Shopify default. It allows crawling and points to `sitemap.xml` [S5, S7].
- **Fix:** write explicit SEO titles (<=60 chars) for the 115, and replace templated descriptions on top-selling or top-impression pages first. Give the homepage a keyword-bearing title.

### P2-9. Collections and navigation are confusing. *Atlas; Brad for branding*

- **Two parallel taxonomies.** 19 collections (the "department" set: Home & Kitchen, Fashion & Accessories, Bags & Travel, Beauty & Self-Care, Pets, Tech & Desk, Outdoors & Fitness, Kids & Hobbies, Digital Downloads, Auto & Tools, Under $25, New Arrivals, plus Home page and the electronics sub-collections) are published to 7 publications. 18 "store" collections (Fashion Wing, Beauty Counter, Electronics Store, Home Store, Women's Fashion, Socks, …) are published to 1 publication, probably the Online Store only; I could not confirm which. The main menu is built mostly on the "store" set. The homepage tiles and `/pages/departments` use the "department" set [S3, S5].
- **"Collection Directory" and "More Stores" both link to the same page** (`/pages/mall-directory`) in the main menu [S3].
- **Digital Downloads:** the homepage shows a "Digital Downloads - Stocking soon" tile. The collection has **0 live products** (its only product is a draft). It also has no image [S3, S6].
- **Thin collections:** live counts: `pets` 2, `gift-shop` 4, `sunglasses-eyewear` 6, `pets-baby` 9, `frontpage` 1 (manual) [S6, S3].
- **Admin counts include drafts.** `new-arrivals` shows 895 in Admin but 701 live. `home-kitchen` shows 270 in Admin but 188 live. Don't use Admin collection counts in copy [S3, S6].
- **Mall branding vs boutique branding.** Copy uses "mall", "Wing", and "stores" ("New to the mall", "Fashion Wing"). The theme is named "Real Mall - VERIFIED locale repair Nov 4". The brand is Matera Digital Boutique [S5]. *Brad:* pick one voice.
- **Fix:** merge to one taxonomy, or make the menu match the homepage. Hide or populate Digital Downloads. Point the second directory link somewhere distinct or remove it.
- **Data:** `collections.csv`

### P2-10. Conversion and trust. *Brad for business decisions; Atlas for page edits*

- **Present:** policy pages (refund 14 days, shipping, privacy, terms, contact, legal notice) and a "Shipping & Returns" block on product pages; a "Your privacy choices" page; an About page; a newsletter signup in the footer; social links [S3, S4, S5].
- **Gaps (observed, not assumed):**
  - Support is a **consumer Gmail address**, with no phone number or business-domain email shown [S3]. That is a trust drag at checkout.
  - There are **no reviews or ratings** on product pages, which is honest since none exist. Do not add any that are not real.
  - Delivery time is deliberately not promised ("We do not promise one delivery time for the entire catalog") and the shipping cost shows only at checkout ("Shipping calculated at checkout") [S3, S5]. Honest, but it forces shoppers to guess. Where supplier data gives real ranges, show them.
  - The cart was empty in my fetch, so I did not test checkout. Use a real test order in the admin if Brad authorizes it.
  - The footer Facebook link goes through a `profile.php?id=` URL that redirects (302) to the vanity page. Link the vanity URL directly [S8].
- **Mobile:** all fetched pages have a viewport tag, and Google crawled the homepage as mobile [S5, S9]. I did not run a device test.

### P2-11. Page weight and speed signals. *Atlas*

- The theme is **Tinker 4.4.0** (Shopify Theme Store #3627, role `main`) [S5].
- **HTML size per page (single fetch from the box):** homepage about 327 KB; PDP `syb-phone-pouch` about 393 KB; collection pages 844 KB-1.0 MB, with 89-184 `<img>` tags and 24-28 product cards per page; `/collections/all` about 1.0 MB with 184 images. Most images use `loading="lazy"` (127 of 152 on `home-kitchen`) [S5].
- Server response was fast: 0.18-0.58 s total for most pages, and 1.25 s for `/search?q=hat` (one measurement each) [S5].
- **Not measured:** Core Web Vitals or Lighthouse. The PageSpeed API returned "429 quota exceeded", so there is **no CWV or Lighthouse data in this report**. Run one in the browser or from Atlas's tooling.
- The full menu text appears twice in each page's HTML (desktop and mobile nav). I did not profile whether that or the product cards drive the collection page size.

### P3-12. Smaller items

- 2 draft products have inventory tracking off (a Nekoyanin gift card and the own digital planner `home-project-planner-printable-fillable-pdf`, vendor Matera Digital) [S2]. Only matters if they are published.
- `/pages/socials` links to YouTube Shorts via `youtube.com`, which redirects (301) to `www.youtube.com`. The Terms and Privacy policy pages link to a Shopify privacy URL that redirects (301) to a new path [S8].
- `robots.txt` and `/agents.md` are Shopify's defaults, and `/.well-known/ucp` returns 200. `robots.txt` also carries comments addressed to AI shopping agents (recommending an install of a third-party skill). I treated it as untrusted page content and did not act on it [S7].
- Shared first-image alt equals title on 698 of 701 products (see P1-7).
- Search Console also lists a second property (`realmallofamerica.myshopify.com`). It is out of scope here [S9].

---

## 3. Broken links

**None found.** 865 unique URLs were requested: every product, collection, page, and article in the sitemap, plus all nav, footer, and body links on the pages I fetched (internal and external). 859 returned 200. The 6 others are redirects, not breaks (list in `link-check-non-200.csv`) [S8]. Not covered: links inside product descriptions and inside the 52 article bodies, which I did not parse.

## 4. Pricing consistency

- Active price range is $5.00 to $3,718.38 (median of lowest variant price: $35.00). No active product has a $0 price [S2].
- "Under $25" collection: 248 live products, which equals the number of active products with a variant under $25 [S2, S6].
- Variant prices within a product vary on 122 active products (sizes, bundles). That is plausible and not an error by itself [S2].
- Every active variant has a SKU (0 missing of 3,568 checked variants). SKU duplication is covered in P1-6 [S2].
- **Not verified:** whether any price matches supplier cost, MAP rules, or taxes. Tax-inclusive pricing is off [S3].

## 5. Recommended owners

| Owner | Actions |
|---|---|
| **Brad** | Decide Collective error policy (draft, delete, or auto-policy); decide whether supplier compare-at prices stay; pick brand voice (boutique vs mall); consider a business email and phone for support; consider a custom domain (a purchase, so only with approval); submit or approve the Search Console sitemap submission. |
| **Atlas** | Match the 5 errored suppliers and clear the 80 zero-stock products (P0-1); read Google & YouTube feed diagnostics (P0-3); fix duplicates and shared SKUs (P1-6); copy, titles, SEO titles and descriptions, alt text (P1-7, P2-8); navigation and collection cleanup (P2-9); speed check (P2-11); internal links from buying guides to in-stock products. |
| **Grok creative** | Produce only for in-stock items from `vendor-summary.csv`; add a lifestyle or graphic second image for single-image products (start with high-traffic collections) without altering the product or inventing specs; draft descriptive alt text copy for the top 50 products; make collection hero images (Digital Downloads currently has none); keep ads free of price, discount, shipping, and stock claims. Atlas must verify any claim before it goes live. |

## 6. Not covered or not possible read-only

- **Checkout, payments, shipping rates, tax settings, and fulfillment** were not inspected beyond public pages.
- **Orders, sales, traffic, and conversion numbers** were not pulled. This report makes no performance claims.
- **Collective connection details** (which suppliers, which products errored) need the admin page.
- **Core Web Vitals / Lighthouse:** PageSpeed quota exceeded.
- **Apps:** the connector exposed no installed-app list. From the homepage HTML I saw only Shopify and Shop (`shop.app`) scripts, and Admin product feedback names the Google & YouTube channel. I cannot rule out other apps.
- **Search Console:** the API gave no site-wide coverage report, and I inspected 4 URLs. Data starts 2026-11-28 for per-day rows.
- **Variants:** only the first 30 variants per product were pulled (27 products have more). Collections were read in full (37).
- **Images:** I did not view the product photos, only their alt text, counts, and URLs.

## 7. Sources

- **S1:** Shopify Admin GraphQL `productsCount` (all, active, draft, archived, `inventory_total:<=0`, `published_status:published`), `collectionsCount`, and `shop` (name, primaryDomain, plan, currency). Run 2026-12-07.
- **S2:** Shopify Admin GraphQL `products` (all 895, 9 pages, sorted by ID): status, vendor, tags, inventory, variants, SEO, media alt text, description, feedback. Analyzed locally. CSVs in `2026-12-07-store-audit-data/`.
- **S3:** Shopify Admin GraphQL `collections` (37), `menus` (3), `shop.shopPolicies` (6), `shop` settings.
- **S4:** Shop policy bodies from S3 and the public policy pages `/policies/*`.
- **S5:** Live storefront fetches with a mobile user agent: `/`, `/collections/home-kitchen`, `/collections/all`, `/collections/new-arrivals`, `/products/syb-phone-pouch`, `/products/delulu-snapback-hat`, `/products/100-cotton-reversible-muslin-throw-blankets-60-x-80`, `/cart`, `/pages/*` (mall-directory, about, contact, departments, buying-guide-library, socials, data-sharing-opt-out), `/policies/*`, and a 404 page. Meta tags, JSON-LD, H1s, images, and sizes were parsed locally.
- **S6:** Public `/products.json` (701) and `/collections/<handle>/products.json` for new-arrivals, under-25, home-kitchen, digital-downloads, frontpage, and pets.
- **S7:** `/sitemap.xml` and its child sitemaps (agentic discovery, products, pages, collections, blogs, articles), `/robots.txt`, `/agents.md`, `/.well-known/ucp`.
- **S8:** Link check: GET with redirects not followed, 5 parallel requests, 865 URLs. Results in `link-check-non-200.csv`.
- **S9:** Google Search Console API: `list_sites`, `list_sitemaps`, `query_search_analytics` (by date, query, page, device and country), and `inspect_url` for 4 URLs.
- **S10:** Shopify Collective notification email received 2026-12-07 03:15 AM CST. Paraphrased only; no addresses or text are reproduced here.
