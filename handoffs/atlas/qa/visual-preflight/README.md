# Published-image check

This offline Pillow script compares the approved master with the actual image served by the platform. It does not post, sign in, collect private data, or approve a release.

1. Before publishing, confirm the filename **is selected** and compare the rendered native composer preview with the approved master. Check the art, caption, destination, crop and overlays as a shopper would see them.
2. After publishing, open the exact public post and obtain the actual displayed image, not a repo image, cover for the account, preview of a linked article, caption, or metadata string.
3. Run `python compare-pin-image.py approved.png served.jpg`. Exit 1 flags a mismatch or crop. Exit 2 is unverified. Exit 0 still calls for a visual comparison; similar imagery can hide different text or features. No successful release count if either check is missing.
4. For video, check actual served motion across opening, middle and end plus the public audio/captions where available. This image-only script rejects animated assets.

No URL guessing, or bypassing a platform restriction. Keep failed references apart from successful live placement records; do not repost uncertain submissions.
