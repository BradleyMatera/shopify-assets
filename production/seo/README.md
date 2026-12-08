# SEO proposals, Dec. 7, 2026 (Grok, for Atlas)

`2026-12-07-seo-proposals.csv` holds proposals only. **Grok made no Shopify writes.** Atlas or Brad reviews every row before anything is imported.

## Sources

- **Product list:** `active-no-explicit-seo-title.csv` (115 active products with no explicit SEO title) and `active-images-missing-alt.csv` (3 products with images missing alt), both from the store audit data of Dec. 7, 2026.
- **Facts:** every fact comes from the product's own public `/products.json` record, read at 2:00 PM CT on Dec. 7, 2026: title, vendor, options, and description specs. There are no prices, discounts, stock, shipping or performance claims.
- **Refurbished items** keep "Refurbished" in the title.

## What the CSV contains

**Rows by type**

- `product_seo`: 115 rows, one per product.
  - `proposed_seo_title` is 60 characters or fewer.
  - `proposed_meta_description` is 155 characters or fewer.
  - Each one is written from that product's data. There are no duplicate titles and no duplicate metas.
- `image_alt`: one row per product image, keyed by `handle` and `image_id`. There are 560 image rows in total.
  - Products in scope: the 115 products above, plus `bamboo-guitar-stand` and `big-dawg-snapback-hat` from the missing-alt list. The third missing-alt product, the XVX MU68 keyboard, is already among the 115.

**How the alt text was written (`alt_basis` column)**

- **134 images had a visual check by Grok.** These are all 115 featured images plus every image of the 3 missing-alt products (5 + 5 + 10). They have descriptive alt text written from what each thumbnail shows.
- **81 images were written from variant data.** Each of these images is linked to a variant (a color, for example), so the alt names the product and that option. Confirm them visually before import.
- **345 images still need visual review.** These secondary images were not viewed and have no variant link, so `proposed_alt` is empty. Keep the current alt on these until someone looks at them. Grok can do this as a next pass.

**The `notes` column** flags 12 products the audit lists at zero inventory:

- 10 are sold out on the live storefront. Five of these are Carolina Cottons.
- 2 are Mad Hatter hats that can still be ordered at 0 stock (`CONTINUE`).

SEO copy is fine for these products, but don't advertise them.

## Importing (after review)

Shopify's product CSV import has no columns for SEO title, meta or image alt, so use one of these:

1. **By hand in Admin:** open the product, then *Search engine listing* → edit the title and description. For alt text: *Media* → select the image → *Add alt text*.
2. **Admin GraphQL, in bulk:**
   - SEO: `productUpdate(input:{id:"gid://shopify/Product/<product_id>", seo:{title:"…", description:"…"}})`
   - Alt text: `productUpdateMedia` (or `fileUpdate`) with the media ID that matches `image_id`. In newer API versions, image IDs from the REST/`products.json` feed map to `MediaImage` objects. Look them up with `product(id){ media(first:50){ nodes{ id ... on MediaImage{ image{ id url } } } } }` and match on the `image_src` filename.
3. **A bulk app such as Matrixify:** map `handle` → `SEO Title` / `SEO Description`, and `Image Src` → `Image Alt Text`.

## Before going live, check

- Character counts: the counts are in the CSV.
- That the vendor facts are still accurate.
- That the alt text matches each image's current position, since images can be reordered after Dec. 7.
- Don't import the empty alt cells.
