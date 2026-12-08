# Storefront Catalog Audit for Atlas (Dec. 7, 2026)

Grok Bot made this audit from the public `/products.json` feed of materadigitalboutique.myshopify.com, read at 11:42 AM CT on Dec. 7, 2026. It is a read-only data audit: I did not change any listing, and there are no traffic, conversion or sales figures here because Grok has no access to them. Every count below comes straight from the feed.

## Summary

| Check | Count |
|---|---:|
| Products in the feed | 701 |
| Product images in the feed | 5699 |
| Products with no image | 0 |
| Products with only one image | 151 |
| Products with a description under 40 characters | 4 |
| Products with every variant unavailable (sold out) | 36 |
| Products with a $0.00 variant | 0 |
| Titles longer than 90 characters | 28 |
| Duplicate titles | 0 |
| Blank product type / no tags | 0 / 0 |
| Descriptions with claim words (best, #1, guarantee, cure, clinically, FDA) | 41 |

Top vendors by listing count: EasyOptionXY (132), Nekoyanin (86), Kalmar Home (74), XVX Keyboard Channel (52), SpectraUSA (47), The Mad Hatter Company (47), Organic Cotton Mart (43), Goal Five (41), APTHCRY (35), Any Means Necessary Clothing (34).

Top product types: Headphones (31), Socks (29), Computer Accessories (27), Keycap (26), Water-Activated Graphic Liners (24), Pressed Pigments (23), Tees (23), Signature Hat (22), T-Shirts (21), Serving Tray (20), Desktops (17), Tabletop (16).

Every product in the feed shows an `updated_at` of about 11:42 AM CT on Dec. 7. That looks like a bulk sync from an app, not hand edits. Worth knowing when reading recency signals.

## Findings and suggested actions (Atlas or the owner decides)

1. **36 listings are fully sold out.** Many are refurbished PC parts. Hide them or mark them clearly so ads and pins never point at an unavailable product. Creative from Grok only uses products checked as available on the day of production.
- [telescopic-inspection-mirror-underbody-viewing-tool](https://materadigitalboutique.myshopify.com/products/telescopic-inspection-mirror-underbody-viewing-tool)
- [nekoyanin-x-winx-club-lipgloss-lip-treatment](https://materadigitalboutique.myshopify.com/products/nekoyanin-x-winx-club-lipgloss-lip-treatment)
- [linen-bread-bags](https://materadigitalboutique.myshopify.com/products/linen-bread-bags)
- [100-cotton-novelty-embroidered-kitchen-towels-24-x-15](https://materadigitalboutique.myshopify.com/products/100-cotton-novelty-embroidered-kitchen-towels-24-x-15)
- [100-cotton-dishcloths-11-x-11](https://materadigitalboutique.myshopify.com/products/100-cotton-dishcloths-11-x-11)
- [100-cotton-pot-holders-oven-mitt](https://materadigitalboutique.myshopify.com/products/100-cotton-pot-holders-oven-mitt)
- [100-cotton-kitchen-towels-24-x-15](https://materadigitalboutique.myshopify.com/products/100-cotton-kitchen-towels-24-x-15)
- [starter-kit-100-cotton-dishcloth-11-x-11-4-kitchen-towel-24-x-15-2-dish-soaps-1-each-scent](https://materadigitalboutique.myshopify.com/products/starter-kit-100-cotton-dishcloth-11-x-11-4-kitchen-towel-24-x-15-2-dish-soaps-1-each-scent)
- [100-cotton-reversible-muslin-coverlet-80-x-102](https://materadigitalboutique.myshopify.com/products/100-cotton-reversible-muslin-coverlet-80-x-102)
- [all-natural-laundry-detergent-booster](https://materadigitalboutique.myshopify.com/products/all-natural-laundry-detergent-booster)
- [100-cotton-utility-blanket-60-x-48](https://materadigitalboutique.myshopify.com/products/100-cotton-utility-blanket-60-x-48)
- [100-cotton-dish-drying-mat-16-x-18-5](https://materadigitalboutique.myshopify.com/products/100-cotton-dish-drying-mat-16-x-18-5)
- …and 24 more (see the JSON appendix)
2. **151 listings have a single image.** These are good candidates for original lifestyle or illustration images like the batch-003 pins (throw, guitar stand, baskets, travel blanket), provided Atlas approves AI illustration on product pages, which is not done today.
3. **4 listings have almost no description.**
- [aura-pressed-pigment](https://materadigitalboutique.myshopify.com/products/aura-pressed-pigment)
- [crown-pressed-pigment](https://materadigitalboutique.myshopify.com/products/crown-pressed-pigment)
- [passion-pressed-pigment](https://materadigitalboutique.myshopify.com/products/passion-pressed-pigment)
- [starry-lashes](https://materadigitalboutique.myshopify.com/products/starry-lashes)
4. **28 titles run past 90 characters.** These are mostly marketplace-style keyword strings, which truncate in Shopping feeds, Pinterest Rich Pins and social shops. Shorter display titles would help.
- [msi-mag-b650-tomahawk-wifi-computer-gaming-motherboard-am5-atx-ddr5-pcie-4-0-m-2-sata-6gb-s-usb-3-2-gen-2-hdmi-dp-wi-fi-6e-amd-ryzen-7000-series-processors-refurbished](https://materadigitalboutique.myshopify.com/products/msi-mag-b650-tomahawk-wifi-computer-gaming-motherboard-am5-atx-ddr5-pcie-4-0-m-2-sata-6gb-s-usb-3-2-gen-2-hdmi-dp-wi-fi-6e-amd-ryzen-7000-series-processors-refurbished)
- [msi-b760-gaming-plus-wifi-gaming-motherboard-supports-12th-13th-gen-intel-processors-lga-1700-ddr5-pcie-4-0-m-2-2-5gbps-lan-usb-3-2-gen2-wi-fi-6e-atx-refurbished](https://materadigitalboutique.myshopify.com/products/msi-b760-gaming-plus-wifi-gaming-motherboard-supports-12th-13th-gen-intel-processors-lga-1700-ddr5-pcie-4-0-m-2-2-5gbps-lan-usb-3-2-gen2-wi-fi-6e-atx-refurbished)
- [astro-gaming-a50-wireless-headset-base-station-gen-4-compatible-with-xbox-series-x-s-xbox-one-pc-mac-refurbished](https://materadigitalboutique.myshopify.com/products/astro-gaming-a50-wireless-headset-base-station-gen-4-compatible-with-xbox-series-x-s-xbox-one-pc-mac-refurbished)
- [razer-wolverine-v2-chroma-wired-gaming-pro-controller-for-xbox-series-x-s-xbox-one-pc-refurbished](https://materadigitalboutique.myshopify.com/products/razer-wolverine-v2-chroma-wired-gaming-pro-controller-for-xbox-series-x-s-xbox-one-pc-refurbished)
- [asus-rt-ax82u-ax5400-dual-band-wifi-6-gaming-router-game-acceleration-mesh-support-dedicated-port-mobile-boost-mu-mimo-aura-rgb-refurbished](https://materadigitalboutique.myshopify.com/products/asus-rt-ax82u-ax5400-dual-band-wifi-6-gaming-router-game-acceleration-mesh-support-dedicated-port-mobile-boost-mu-mimo-aura-rgb-refurbished)
- [asus-am4-tuf-gaming-x570-plus-wi-fi-zen-3-ryzen-5000-and-3rd-gen-ryzen-atx-motherboard-refurbished](https://materadigitalboutique.myshopify.com/products/asus-am4-tuf-gaming-x570-plus-wi-fi-zen-3-ryzen-5000-and-3rd-gen-ryzen-atx-motherboard-refurbished)
- [skullcandy-jib-true-wireless-earbud-with-microphone-22-hour-battery-life-use-with-iphone-and-android-best-for-gym-and-gaming-bluetooth-earbud-headphones-black-orange](https://materadigitalboutique.myshopify.com/products/skullcandy-jib-true-wireless-earbud-with-microphone-22-hour-battery-life-use-with-iphone-and-android-best-for-gym-and-gaming-bluetooth-earbud-headphones-black-orange)
- [aoc-27g2-27-frameless-gaming-ips-monitor-fhd-1080p-1ms-144hz-nvidia-g-sync-compatible-adaptive-sync-height-adjustable-refurbished](https://materadigitalboutique.myshopify.com/products/aoc-27g2-27-frameless-gaming-ips-monitor-fhd-1080p-1ms-144hz-nvidia-g-sync-compatible-adaptive-sync-height-adjustable-refurbished)
- …and 20 more (see the JSON appendix)
5. **41 vendor descriptions contain claim words.** Grok creative never repeats these claims. Atlas may want a compliance pass on the listings themselves.
- [msi-mag-b650-tomahawk-wifi-computer-gaming-motherboard-am5-atx-ddr5-pcie-4-0-m-2-sata-6gb-s-usb-3-2-gen-2-hdmi-dp-wi-fi-6e-amd-ryzen-7000-series-processors-refurbished](https://materadigitalboutique.myshopify.com/products/msi-mag-b650-tomahawk-wifi-computer-gaming-motherboard-am5-atx-ddr5-pcie-4-0-m-2-sata-6gb-s-usb-3-2-gen-2-hdmi-dp-wi-fi-6e-amd-ryzen-7000-series-processors-refurbished)
- [evga-geforce-rtx-2060-sc-gaming-graphics-card-refurbished](https://materadigitalboutique.myshopify.com/products/evga-geforce-rtx-2060-sc-gaming-graphics-card-refurbished)
- [gamdias-rgb-gaming-pc-power-supply-750w-750-watt-psu-kratos-m1-750b-refurbished](https://materadigitalboutique.myshopify.com/products/gamdias-rgb-gaming-pc-power-supply-750w-750-watt-psu-kratos-m1-750b-refurbished)
- [steelseries-arctis-nova-7p-wireless-multi-system-gaming-mobile-headset-refurbished](https://materadigitalboutique.myshopify.com/products/steelseries-arctis-nova-7p-wireless-multi-system-gaming-mobile-headset-refurbished)
- [msi-a520m-a-pro-gaming-motherboard-refurbished](https://materadigitalboutique.myshopify.com/products/msi-a520m-a-pro-gaming-motherboard-refurbished)
- [evga-geforce-rtx-3070-xc3-ultra-gaming-refurbished](https://materadigitalboutique.myshopify.com/products/evga-geforce-rtx-3070-xc3-ultra-gaming-refurbished)
- [asus-rog-strix-b550-f-gaming-amd-am4-zen-3-ryzen-5000-3rd-gen-ryzen-atx-refurbished](https://materadigitalboutique.myshopify.com/products/asus-rog-strix-b550-f-gaming-amd-am4-zen-3-ryzen-5000-3rd-gen-ryzen-atx-refurbished)
- [logitech-g910-orion-spark-rgb-mechanical-gaming-keyboard-with-arm-rest-refurbished](https://materadigitalboutique.myshopify.com/products/logitech-g910-orion-spark-rgb-mechanical-gaming-keyboard-with-arm-rest-refurbished)
- [razer-wolverine-v2-chroma-wired-gaming-pro-controller-for-xbox-series-x-s-xbox-one-pc-refurbished](https://materadigitalboutique.myshopify.com/products/razer-wolverine-v2-chroma-wired-gaming-pro-controller-for-xbox-series-x-s-xbox-one-pc-refurbished)
- [asus-rt-ax82u-ax5400-dual-band-wifi-6-gaming-router-game-acceleration-mesh-support-dedicated-port-mobile-boost-mu-mimo-aura-rgb-refurbished](https://materadigitalboutique.myshopify.com/products/asus-rt-ax82u-ax5400-dual-band-wifi-6-gaming-router-game-acceleration-mesh-support-dedicated-port-mobile-boost-mu-mimo-aura-rgb-refurbished)
- …and 31 more (see the JSON appendix)
6. **Licensed or brand-name listings** appear among supplier products, for example co-branded cosmetics and name-brand refurbished electronics. Grok creative avoids these brands and characters entirely. Any ad that features them needs Atlas to confirm licensing.
7. **Mascot-friendly categories with no creative yet:** keycaps (Nova), socks (Finn), serving trays and kitchen textiles (Margo or Squeaks). Batch 003 covered keycaps, packing cubes, baskets, the throw, the guitar stand and the travel blanket.

## Method

- **Feed:** `GET /products.json?limit=250&page=1..3`. That returned 701 products, all of them.
- **Sold out:** no variant has `available: true`.
- **Short description:** body text under 40 characters after stripping HTML.
- **Claim scan:** a case-insensitive regex over the stripped body text.
- **Not covered:** theme speed, SEO meta, collections and page content. Those are outside the products feed.

## Appendix (JSON)

```json
{
"soldout": [
"telescopic-inspection-mirror-underbody-viewing-tool",
"nekoyanin-x-winx-club-lipgloss-lip-treatment",
"linen-bread-bags",
"100-cotton-novelty-embroidered-kitchen-towels-24-x-15",
"100-cotton-dishcloths-11-x-11",
"100-cotton-pot-holders-oven-mitt",
"100-cotton-kitchen-towels-24-x-15",
"starter-kit-100-cotton-dishcloth-11-x-11-4-kitchen-towel-24-x-15-2-dish-soaps-1-each-scent",
"100-cotton-reversible-muslin-coverlet-80-x-102",
"all-natural-laundry-detergent-booster",
"100-cotton-utility-blanket-60-x-48",
"100-cotton-dish-drying-mat-16-x-18-5",
"100-cotton-throw-blankets-52-x-65",
"100-cotton-patterned-large-throw-blankets-58-x-62",
"dish-soap",
"100-cotton-table-napkins-14-x-14-4",
"100-cotton-reversible-muslin-baby-blankets-30-x-40",
"100-cotton-turkish-towels",
"cook-clean-bundle-100-cotton-dish-drying-mat-16-x-18-5-2-100-cotton-pot-holders",
"queen-mid-century-ivory-cream-velvet-upholstered-platform-bed-with-headboard",
"puzzle-piece-coasters-s-4",
"3-season-sleeping-bag",
"bling-gold-cuban",
"drip-slime-green",
"wmns-lettuce-edge-quarter-socks-pale-blue",
"wmns-lettuce-edge-quarter-socks-heather-gray",
"pretty-much-broke\u00ae-puff-print-tee-vintage-black-w-black",
"wmns-lettuce-edge-quarter-socks-butter-yellow",
"bathroom-set-maebrie-5-piece-brown",
"100-cotton-reversible-muslin-throw-blankets-60-x-80",
"emilia-mirror-20-piece-flatware-set",
"prey-long-sleeve-t-shirt",
"brawl-mens-sweatpants",
"cross-arms-pullover-hoodie-black",
"blood-drip-leggings",
"club-crew-t-shirt-8600"
],
"nodesc": [
"aura-pressed-pigment",
"crown-pressed-pigment",
"passion-pressed-pigment",
"starry-lashes"
],
"longt": [
"msi-mag-b650-tomahawk-wifi-computer-gaming-motherboard-am5-atx-ddr5-pcie-4-0-m-2-sata-6gb-s-usb-3-2-gen-2-hdmi-dp-wi-fi-6e-amd-ryzen-7000-series-processors-refurbished",
"msi-b760-gaming-plus-wifi-gaming-motherboard-supports-12th-13th-gen-intel-processors-lga-1700-ddr5-pcie-4-0-m-2-2-5gbps-lan-usb-3-2-gen2-wi-fi-6e-atx-refurbished",
"astro-gaming-a50-wireless-headset-base-station-gen-4-compatible-with-xbox-series-x-s-xbox-one-pc-mac-refurbished",
"razer-wolverine-v2-chroma-wired-gaming-pro-controller-for-xbox-series-x-s-xbox-one-pc-refurbished",
"asus-rt-ax82u-ax5400-dual-band-wifi-6-gaming-router-game-acceleration-mesh-support-dedicated-port-mobile-boost-mu-mimo-aura-rgb-refurbished",
"asus-am4-tuf-gaming-x570-plus-wi-fi-zen-3-ryzen-5000-and-3rd-gen-ryzen-atx-motherboard-refurbished",
"skullcandy-jib-true-wireless-earbud-with-microphone-22-hour-battery-life-use-with-iphone-and-android-best-for-gym-and-gaming-bluetooth-earbud-headphones-black-orange",
"aoc-27g2-27-frameless-gaming-ips-monitor-fhd-1080p-1ms-144hz-nvidia-g-sync-compatible-adaptive-sync-height-adjustable-refurbished",
"apevia-atx-es600w-essence-600w-atx-semi-modular-gaming-power-supply-with-auto-thermally-controlled-refurbished",
"apevia-atx-es700w-essence-700w-atx-semi-modular-gaming-power-supply-with-auto-thermally-controlled-refurbished",
"alienware-aw2724hf-27-ips-fhd-gaming-monitor-360hz-amd-free-sync-premium-vesa-hdmi-displayport",
"logitech-g933-artemis-spectrum-rgb-7-1-surround-sound-wireless-gaming-headset-refurbished",
"zime-winner-gaming-headphones-65ms-low-latency-tws-bluetooth-earphone-with-mic-bass-audio-sound-positioning",
"periphio-ecto-gaming-pc-desktop-computer-tower-16gb-ram-120gb-ssd-500gb-hdd-refurbished",
"periphio-leviathan-prebuilt-vr-gaming-desktop-computer-overclocked-geforce-rtx-3070-8gb-refurbished",
"periphio-ghoul-prebuilt-gaming-pc-computer-tower-16gb-ram-120gb-ssd-500gb-hdd-refurbished",
"starter-kit-100-cotton-dishcloth-11-x-11-4-kitchen-towel-24-x-15-2-dish-soaps-1-each-scent",
"blue-floral-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-addy-delft",
"neutral-herringbone-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-henry-stone",
"green-floral-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-addy-spruce",
"gold-floral-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-addy-ochre",
"charcoal-grid-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-greer-nocturne",
"neutral-floral-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-addy-tuffet",
"blue-herringbone-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-henry-chambray",
"green-herringbone-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-henry-verbena",
"golden-brown-grid-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-greer-acorn",
"acacia-wood-octagon-serving-tray-rustic-wooden-tray-for-coffee-table-kitchen-or-home-decor",
"golden-herringbone-jacquard-woven-throw-blanket-reversible-cotton-throw-made-in-usa-henry-goldenrod"
],
"claims": [
"msi-mag-b650-tomahawk-wifi-computer-gaming-motherboard-am5-atx-ddr5-pcie-4-0-m-2-sata-6gb-s-usb-3-2-gen-2-hdmi-dp-wi-fi-6e-amd-ryzen-7000-series-processors-refurbished",
"evga-geforce-rtx-2060-sc-gaming-graphics-card-refurbished",
"gamdias-rgb-gaming-pc-power-supply-750w-750-watt-psu-kratos-m1-750b-refurbished",
"steelseries-arctis-nova-7p-wireless-multi-system-gaming-mobile-headset-refurbished",
"msi-a520m-a-pro-gaming-motherboard-refurbished",
"evga-geforce-rtx-3070-xc3-ultra-gaming-refurbished",
"asus-rog-strix-b550-f-gaming-amd-am4-zen-3-ryzen-5000-3rd-gen-ryzen-atx-refurbished",
"logitech-g910-orion-spark-rgb-mechanical-gaming-keyboard-with-arm-rest-refurbished",
"razer-wolverine-v2-chroma-wired-gaming-pro-controller-for-xbox-series-x-s-xbox-one-pc-refurbished",
"asus-rt-ax82u-ax5400-dual-band-wifi-6-gaming-router-game-acceleration-mesh-support-dedicated-port-mobile-boost-mu-mimo-aura-rgb-refurbished",
"asus-am4-tuf-gaming-x570-plus-wi-fi-zen-3-ryzen-5000-and-3rd-gen-ryzen-atx-motherboard-refurbished",
"asus-rog-strix-z690-g-gaming-wifi-6e-lga-1700-intel-12th-gen-refurbished",
"kingstar-tws-bluetooth-5-0-gaming-wireless-earbuds",
"gaming-grip-with-portable-charger-cooling-fan",
"old-world-map-full-desk-coverage-gaming-and-office-mousepad",
"creative-sound-blasterx-h7-tournament-edition-7-1-gaming-headset-black-refurbished",
"logitech-g502-proteus-core-tunable-gaming-mouse-refurbished",
"logitech-gaming-g413-wired-keyboard-refurbished",
"periphio-warp-gaming-pc-computer-amd-athlon-3000g-16gb-ddr4-ram-500gb-ssd-refurbished",
"j900-honeycomb-hollow-wired-gaming-mouse",
"periphio-reaper-gaming-pc-computer-16gb-ram-500gb-ssd-refurbished",
"logitech-g-pro-x-superlight-wireless-gaming-mouse-refurbished",
"astro-gaming-logitech-g-a20-gen-2-wireless-headset-playstation-white-blue",
"periphio-reaper-gaming-pc-amd-ryzen-5-refurbished",
"xvx-imd-ice-crack-pattern-shine-through-oem-profile-keycap-set",
"liquid-glitter-eyeshadow-dazzling-gaze",
"mesh-produce-bags",
"mesh-shopping-bag",
"organic-sateen-pillowcases",
"muslin-produce-bags",
"100-cotton-dishcloths-11-x-11",
"100-cotton-kitchen-towels-24-x-15",
"starter-kit-100-cotton-dishcloth-11-x-11-4-kitchen-towel-24-x-15-2-dish-soaps-1-each-scent",
"hanging-travel-toiletry-bag",
"slim-minimalist-design-travel-neck-wallet",
"travel-blanket-pillow",
"upf-50-performance-polo",
"usa-flag-pocket-31pkt",
"freasy-womens-relaxed-fit-hoodie",
"fast-free-womens-workout-shorts",
"river-retriever-t-shirt"
]
}
```
