> Moved word for word from CLAUDE.md on 2026-12-26. Last checked against live systems 2026-07-03, so confirm any status, price or ID before relying on it. If this file and CLAUDE.md disagree, CLAUDE.md wins.

## LEAD ENGINE — PERMANENT RULES (built May 31, 2026)

### EXPERT PANEL REVIEW
Every major build passes a 7-agent independent-scoring + adversarial red-team panel benchmarked head-to-head vs named competitors ($1K/mo tools), looped until all score 90+ (cap 8 rounds), run autonomously.

May 31 build (lead engine only): 4 rounds, 30+ fixes, final avg 82.1 (Scoring 86, Compliance 82, Reliability 87, Marketing 87, Data Science 84, Competitor 71, Security 78). Remaining gaps architectural.

June 1 build (full system): R1 avg 52.0 (Sales 52, Tech 71, Compliance 52, Marketing 51, Data Science 61, Competitor 58, Red Team 19). 90+ NOT achievable through code — gaps are business-level: 0 clients, minor status, Venmo-only, no legal entity, no testimonials. Code fixes applied: FTC disclosure updated to proactive, .gitignore hardened, Gmail node flagged, backup key flagged. Honest verdict: infrastructure is sophisticated, business hasn't validated PMF yet.

### MARKETING SEQUENCE
Never AI cold-call as first touch. Channel-availability-aware routing (email → text → form → in-person). Trigger-timed first, warm call ONLY after prior engagement. Text/call require prior express consent (TCPA).

### GUARDRAILS
Spend caps + circuit breakers on all paid APIs. DNC/suppression scrub before every contact. Email domain audit before any mass send. Kill switch (`python3 boss_command.py engine pause`) on every autonomous system. Google Places: $300 credit expires Aug 7 2026. Daily cap $4 (125 queries), weekly cap $28 (875 queries), hard-stop at 80% total. Added June 1 2026 to lead_engine.py SpendTracker. ntfy alerts on cap hit.

### SCORING PHILOSOPHY
Score = chronic, documented, capacity-independent BUY-QUALITY. Timing = separate field (when to contact). Busy ≠ buyable. Storm/surge feeds timing (recovery window 12d post-surge), NOT quality score. Chronic pain (reachability complaints, voicemail mentions, weak rating + phone issues, no website) = buyer-ready signals. Capacity-to-act: slammed solo operators mid-storm get delayed, not prioritized.

### EXCLUSIONS (hardcoded in lead_engine.py)
- 903/430 → in-person East Texas queue, NEVER auto-dialed
- 318/985 → DISCARD entirely (Louisiana)
- 850 → DISCARD (FL panhandle in-person window expired 2026-06-15, now auto-discarded via _FL_PANHANDLE_CUTOFF in lead_engine.py)
- Other USA → expansion-watchlist only, never dialed

### LEAD ENGINE FILES
| Component | Location |
|-----------|----------|
| Engine | scripts/lead_engine.py |
| ATLAS→BOSS Tunnel | scripts/atlas_boss_tunnel.py |
| Kill Switch | atlas_data/engine_state.json |
| Spend Tracker | atlas_data/spend_tracker.json |
| Suppression List | atlas_data/suppression.json |
| Audit Trail | atlas_data/audit_trail.json |
| Leads Queue | atlas_data/leads_queue.json |
| Outcomes | atlas_data/outcomes.json |
| Prospect Targets | atlas_data/prospect_targets.json |
| Scraped Email Leads | leads_ready.json |
| Contact Sequence State | atlas_data/contact_sequence.json |
| Dashboard (Engine) | bosssystems.co/engine.html |
| Dashboard (Ops) | bosssystems.co/ops.html |
| Dashboard Data | engine_report.json (GitHub) |
| Ops Report Data | ops_report.json (GitHub) |
| Ops Report Script | scripts/ops_report.py |
| Pipeline Sync WF | n8n: FV413faAXiMk1CiY (webhook: pipeline-sync) |

### ENGINE COMMANDS
```bash
python3 boss_command.py engine pause     # Kill switch ON
python3 boss_command.py engine resume    # Kill switch OFF
python3 boss_command.py engine status    # State + spend + counts
python3 boss_command.py sync             # Push call-ready leads to Auto Caller
python3 boss_command.py outcomes         # Pull call outcomes from Retell
python3 boss_command.py ops              # Generate + push ops dashboard report
python3 lead_engine.py run              # Full cycle (includes sync + outcomes)
python3 lead_engine.py discover         # Signals only
python3 lead_engine.py export           # Push report to GitHub
python3 lead_engine.py sync             # Push leads to pipeline
python3 lead_engine.py outcomes         # Pull Retell outcomes
python3 lead_engine.py ingest-scraped  # Import scraped email leads from leads_ready.json
python3 lead_engine.py outcome <id> <type>  # Record lead outcome
python3 lead_engine.py reweight         # Trigger learning loop
python3 lead_engine.py consent <id> <method>  # Record TCPA consent event
python3 lead_engine.py suppress <phone> [reason]  # Add to suppression list
python3 prospect_scorer.py --output-json # Score prospects + write to prospect_targets.json
python3 ops_report.py                    # Generate + push unified ops report
```

---

