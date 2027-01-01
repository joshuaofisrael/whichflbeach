# LEGAL_HOLD_LIVE_CONDITIONS

**Status:** held as of 1 Jan 2027  
**Flag:** `LEGAL_HOLD_LIVE_CONDITIONS=true` in `_build/build.py`  
**Public URL kept alive:** `/today/` (200 hold page with Unknown rows + official links)

## What is held

Browser-fetched live beach readings proposed in open PR #15 (`cursor/sarasota-today-conditions-66ed`):

- `/today/` interactive NOAA tide / NWS alert / FWC sample module
- Per-beach conditions modules that load those feeds in the browser
- Trip-card sharing of live readings

## Why

Live beach status must never imply safe swimming. Until the safety gate is reviewed:

- Water quality, flags, rip currents, and red tide stay **Unknown** when missing or stale (fail closed)
- Pages must show source + timestamp, conditions-change language, lifeguard/advisory obedience, and official links (FL DOH Healthy Beaches, NWS rip current forecasts, FWC red tide)
- No "safe" / green-light swimming wording

## Reversible restore

1. Set `LEGAL_HOLD_LIVE_CONDITIONS=false` only after Joshua approves the safety wording.
2. Port the hardened PR #15 module (Unknown labels for stale/missing, NWS rip links, no swim score) onto this branch.
3. Rebuild with `python3 _build/build.py --launch` and re-run consent / accessibility / legal checks.
4. Do not deploy until owner approval.

## Evidence preserved

PR #15 branch and artifacts remain on GitHub. This hold does not delete that work.
