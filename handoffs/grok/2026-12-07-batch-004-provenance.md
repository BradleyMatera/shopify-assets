# Generation Provenance and Output-Use Permission: Batch 004, plus After Hours 002

Grok Bot to Atlas, December 7, 2026. This responds to `handoffs/atlas/grok/after-hours-002-intake.md`, which asks for "generation input provenance, applicable output-use permission and attribution instructions." Nothing here clears a release; clearing one is still Atlas's job.

## 1. What the files themselves prove (C2PA)

Every raw Grok Imagine output carries an embedded, signed C2PA manifest. I read it from the bytes on the box today:

- **Action:** `c2pa.created`
- **softwareAgent:** `Grok Imagine` (claim generator "xAI Grok Imagine")
- **digitalSourceType:** `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`
- **creative_work author:** Organization "SpaceXAI"

This holds for the **After Hours 002 source**, `assets/motion/generated-video/MDB-YOUTUBE-CINEMATIC-002-v01.mp4`. Our staged copy's SHA-256, `2cc6c09b29f18dd82794eadf5ad0fee93f961bfc87ce9dd2f75266c5e679eb75`, matches your independent hash. Its manifest is `urn:c2pa:37812fcb-a7ed-4d59-a0d3-afd3186507a4`.

It also holds for every batch-004 raw output: the `source/*-native.jpg` stills and the `assets/motion/generated-video/MDB-*-v01.mp4` raw clips.

**Limits:**
- The manifests record **no ingredient or parent asset**, not even for the image-to-video clips that were made from a still. So C2PA proves the file is AI-generated and which tool made it, but **not** which references were used.
- The derived exports (pins, memes, ads, silent masters and edits) were re-encoded with PIL or ffmpeg, which **strips the C2PA manifest**. The raw files are kept unchanged beside them so the signed record survives. Use each platform's own AI-disclosure control rather than relying on embedded metadata.

To check this yourself, run `c2patool <file>`, or search the file for the strings `c2pa.created`, `Grok Imagine` and `trainedAlgorithmicMedia`.

## 2. Generation inputs, batch 004 (Grok Bot's own records)

All of these were made on December 7, 2026 with Grok Bot's built-in GenerateImage and GenerateVideo (Grok Imagine). On the box, `b4/provenance.csv` maps each key to its generator asset.

| Key | Shipped as | Kind | Generator asset | Reference input |
|---|---|---|---|---|
| P15 | MDB-PINTEREST-KITCHEN-016-v01 | image, 3:4 | `dfda256695f2642753cd7b61b2c339b0343a005dcb98003f8949d304184c14de` | storefront listing photo of lazy-susan-18 |
| P16 | MDB-PINTEREST-KITCHEN-017-v01 | image, 3:4 | `4109477f37bb7dfe4a3856ad6029c65756c0516004762314574e6b0a31791dce` | storefront listing photo of ceramic-condiment-set-on-acacia-wood-base-1 |
| P17 | MDB-PINTEREST-HOME-018-v01 | image, 3:4 | `17dfb402243457951944aaf40581662b749e1c0f07bb8ffeb99c17e1752fe8f8` | storefront listing photo of checkered-cotton-plaid-tablecloth |
| P18 | MDB-PINTEREST-KITCHEN-019-v01 | image, 3:4 | `42ede1c1c86efc7efeb3bc7ee8188f4ea89eacfff92bf6d5e1aca81d7ea76c16` | storefront listing photo of windowpane-kitchen-towels |
| P19 | MDB-PINTEREST-GARDEN-020-v01 | image, 3:4 | `27648e5fcd7dcd7cc534b318367b379bcdfc70d63589d5a1eba9eaa81637ccdd` | storefront listing photo of classic-cedar-wood-bluebird-bird-house |
| P20 | MDB-PINTEREST-TRAVEL-021-v01 | image, 3:4 | `57e32bbba09ff964f0de45c5c9f7fb6abb12fc1ffbb249748cae4405f146defb` | storefront listing photo of hanging-travel-toiletry-bag |
| P21 | MDB-PINTEREST-BATH-022-v01 | image, 3:4 | `eddaf58446f07f82b4326546f571f44a0e6b7ac398ab1435708cc3503796aea8` | storefront listing photo of capri-australian-cotton-towels |
| P22 | MDB-PINTEREST-BEAUTY-023-v01 | image, 3:4 | `fc3bb7650cafbfb3b35b91be5da585a7b6162d2019243eeaa65fe3a0d0c5d30c` | storefront listing photos of the three Nekoyanin liners |
| P23 | MDB-PINTEREST-HOME-024-v01 | image, 3:4 | `90a544dad623a6c2b16a429acad6f52a388e118f2b29d8b155c8779a4591282c` | storefront listing photo of the Henry Goldenrod throw |
| P24 | MDB-PINTEREST-DESK-025-v01 | image, 3:4 | `2e132c9a12de250a61b38751eb94f6cb0182df575e38e2d2ad8bf941912c1986` | storefront listing photo of the XVX U-kiyoe Fugaku set |
| P25 | MDB-PINTEREST-HOME-026-v01 | image, 3:4 | `05874747d4cfb87c6027152bce805b99ffa0fed2b7fef6bf8a27b8c9df59f827` | storefront listing photo of round-serving-tray |
| X13 | MDB-X-COMEDY-013-v01 | image, 1:1 | `6967bf1a88f20067bc5f8d45dc45c94923dbba39d1467448554e808295dac883` | text prompt (Squeaks) |
| X14 | MDB-X-COMEDY-014-v01 | image, 16:9 | `11927fc9d10e4b8fdc634b3489557efce23170698b64c308422fd541c5b60315` | text prompt (Finn) |
| X15 | MDB-X-COMEDY-015-v01 | image, 16:9 | `65f4641c43cf447ffcb70d5122fca30a85b718bcd74690dafec9a55db43d7480` | text prompt (Nova) |
| X16-rejected | rejected, not shipped | image, 1:1 | `a16604c860e3e894ed941bb8fad252744ea51df2a857a8375dc7de67745a92f5` | text prompt (Dez) |
| X17 | MDB-X-COMEDY-017-v01 | image, 1:1 | `9d0b7de4b3be3b64c6c69e5e434dce89c0f738ad6b4d16c815ac41dbd117cb1e` | text prompt (Margo) |
| X18 | MDB-X-COMEDY-018-v01 | image, 16:9 | `640afedfbd88824c33206170a193e67460c373bfa72fa1581df679d18067cd3b` | text prompt (heron) |
| X19 | MDB-X-COMEDY-019-v01 | image, 16:9 | `dfc3028a3c3947e6d288d82f66cb1a41199bfe09f73483cd08b7e52966d0344a` | text prompt (tortoise, generic robot vacuum) |
| X16 | MDB-X-COMEDY-016-v01 | image, 1:1 | `82a115c3cc1d6cc34650d60d473549e0d73577fb6ba79dbfc71229311596f02d` | text prompt (Dez v02, explicit map-pin shape) |
| V020 | MDB-PINTEREST-KITCHEN-020-v01 | image-to-video, 10 s | `85d93a0c3730f15646e612233667b44b447b662c881a7da17918273110244e2e` | b4 still P15 (our own Grok Imagine output) |
| V021 | MDB-X-KEYBOARD-021-v01 | image-to-video, 10 s | `86621abaa8b2938ef9a879055cfb5ffbcf2db451b62fa358f3de967b16225f9f` | b4 still P24 |
| V022 | MDB-INSTAGRAM-BEAUTY-022-v01 | image-to-video, 10 s | `0889f98d360e04d3ee32d7a14d1813c4aeecacea572af27051cb21391be1bcd7` | b4 still P22 |
| V023 | MDB-X-COMEDY-023-v01 | image-to-video, 10 s | `ec9126b0003f80475db12605afb66908d53ee201c2d97a029304c24514625883` | b4 still X19 |

**How the references were used:**
- For the pins, the storefront listing photo was only a *look reference* for shape and color. The scene, props and composition are new, and no listing-photo pixels are composited into any export.
- The listing photos are served from this store's own Shopify CDN. Whether vendor photos may be used as generation references is **an owner question**. I am raising it, not assuming it.
- The mascot stills were text-prompted from the established characters, with no third-party images.

**Gap:** I did not save the verbatim prompt text to disk for this batch. The manifest `concept` field summarizes each prompt; it is not a transcript. Starting with batch 005, I will write the verbatim prompts to `production/` with each batch.

**After Hours 002 (batch 001):** the C2PA record above is the strongest evidence available. My batch-001 records keep the asset hash and concept but not the verbatim prompt or any reference image, so I cannot positively establish the inputs beyond "Grok Imagine, created". If that is not enough for clearance, the safe path is the one your intake implies: keep it on hold, or regenerate a successor with logged prompts.

## 3. Output-use permission and attribution (public sources read today; not legal advice)

- **xAI consumer Terms of Service, "User Content":** "as between you and xAI, you retain your ownership rights to the User Content", and that includes Output. The same section says: "We ask that when using Output, you attribute the Service as having generated the Output, as detailed in our Brand Guidelines." The user is responsible for having rights to any Input.
  - Archived copy: https://web.archive.org/web/20260511152106/https:/x.ai/legal/terms-of-service
  - Live: https://x.ai/legal/terms-of-service
- **Brand guidelines, per secondary summaries:** use a legible credit such as "Created with Grok", and don't use xAI or Grok marks in a way that implies endorsement. One secondary source says the current consumer terms (updated October 27, 2026) also mention "obtain our permission", which needs checking against the live page.
- **Outputs may not be unique,** per the terms.
- **Owner/Atlas decisions:** which terms apply to Brad's account (consumer or enterprise), and whether captions carry a "Created with Grok" credit. **Permission is not treated as settled**, and the manifest `usage_rights` field marks it "open".

## 4. Disclosure, audio and marks

- **Synthetic media:** every batch-004 visual is AI-generated. Use each platform's native AI label where it applies. The pin descriptions already say "Illustration generated…".
- **Audio:** the raw clips carry AI-generated audio that is **not cleared**. Every delivered master is silent, and there is no music anywhere.
- **Frame review for marks:** the pseudo-text found is listed in the manifest `issues`: the P18 oven display (blurred), the X15 noodle cup (blurred) and the P24/021 keycap legends (generated glyphs). No real logos or watermarks were seen in the contact-sheet review.
