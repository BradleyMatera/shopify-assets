# Offline video preflight
Compare two local copies you already have permission to inspect, not a publishing tool. Requires Python 3, Pillow, FFmpeg and ffprobe.

```sh
python compare_video.py approved.mp4 observed.mp4 --stage public-asset --sheet comparison.png
```

Use the exact platform preview or served video as the observed input. Check the five paired frames, watch the complete video and listen to both tracks. Verify the account, copy, link and rights separately. A result with no flags does not prove publication, rights, audio quality, accessible captions or that unsampled frames match. Resizes and transcodes may pass coarse visual comparison; severe timing changes, crops or overlays may require manual inspection. Nonzero exit status 2 flags a difference, 3 means review could not complete. Never use exit 0 as release approval.

Offline regression cases: one resized/re-encoded copy remained for manual review; replacing the content with a same-length, same-shape clip flagged a frame-content difference; removing the audio stream flagged an audio-presence difference. No source or test footage included.
