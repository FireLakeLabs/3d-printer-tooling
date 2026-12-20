# Capture an outline locally

Use an overhead photo with a visible, measured paper rectangle and separated objects. Include an edge view or measure depth, clips, thick grips and pivot offsets. Capture each resting state. A cutting mat may have inch squares even with a metric border. Check against an independent known length. A calibrated plane can still oversize an elevated edge. Do not transfer the photo to an external service without permission.

For Tracefinity use the local URL in settings. Confirm GET /api/version returns JSON. In the web editor verify the four corners, paper size and tracer, then inspect the actual outline. Save a project note with a few reference dimensions, corrections, pocket depth and extra clearance. Keep original photos in private/ unless cleared for publication. A printed scale outline or shallow test ring can reveal width errors. Full-depth stability and withdrawal need separate checks.

## Agent access

The following internal routes were exercised on 0.12.0 with local open access. Verify on upgrades. Example for one **A4** image with automatic corners, using curl and jq when installed. Set photo to the absolute image path. Work inside an ignored scratch directory. The base URL must be the intended local service. Inspect the corners before committing them. The application may discard the uploaded copy after correction.

```sh
base=http://127.0.0.1:13042
curl -fsS -F "image=@$photo" "$base/api/upload" > upload.json
jq '.detected_corners' upload.json
session="$base/api/sessions/$(jq -er .session_id upload.json)"
jq -e '{corners:.detected_corners,paper_size:"a4"} | select(.corners|length==4)' upload.json > corners.json
curl -fsS --json @corners.json "$session/corners"
curl -fsS --json '{"tracer":"isnet"}' "$session/trace" > trace.json
jq '.polygons | length' trace.json
```

If corners are missing, adjust manually. Review the polygons before using defaults for a disposable trial with POST of {} to the session's /generate route. The response has a relative stl_url. Fetch only the expected local /storage/ path. Use the editor for sizing and fitting. Files in a trace session are temporary evidence until saved with the project. For a 3D cradle or hood switch to [design](design.md).
