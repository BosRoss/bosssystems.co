> Moved word for word from CLAUDE.md on 2026-12-26. Last checked against live systems 2026-07-03, so confirm any status, price or ID before relying on it. If this file and CLAUDE.md disagree, CLAUDE.md wins.

## THE TECH STACK

| Tool | What | Access |
|------|------|--------|
| n8n Cloud | All automation | jamross.app.n8n.cloud |
| Retell AI | Voice agents | retellai.com |
| Google Sheets | Pipeline + Command Center | IDs below |
| Google Places API | Lead scraping | Key: AIzaSyC-HHg... (config.sh) $300 credit exp Aug 7 |
| ntfy.sh | Boston's alerts + agent tasks | bossai-bostonrossall-alerts / bossai-agent-tasks |
| Claude claude-sonnet-4-6 | AI brain | Default model |

**Google Sheets:**
- Command Center: `1mG7_bvxAmJZ4wmqn9rw5lmYhkI1YKyoUjilomeEvg2Q`
- Pipeline: `141JQBK7uq2Ol9inoOtqr9_JJ5EeTqgwPDVlf6TsKWZ4`

---

## THE 6 DIVISIONS

### THE POSSE — Outbound Sales
| Workflow | ID | Status |
|----------|-----|--------|
| Auto Caller (n8n) | UQGW8QuaSLb9Euyh | DEACTIVATED Jun 9 — n8n Cloud can't reach Retell API. Permanently replaced by local auto-caller. |
| Auto Caller (local) | LaunchAgent com.boss.auto-caller | REPLACED Jun 25 by GitHub Actions cloud version. |
| Auto Caller (cloud) | GitHub Actions boss-automation | Active — 10am/2pm CT weekdays, 15/batch, 50/day cap. BosRoss/boss-automation repo. |
| Hot Lead Nurture | DjP6dUbaiM8NEJAH | Active |
| Close Follow-Up | 3EAOpiB49bt4mo2J | Active |
| Mystery Caller | Jcjqj1KndtXsj9yi | Active — free lead magnet |
| Cold Email Outreach (n8n) | WY9QQU8gSSaKO9kD | PERMANENTLY DEACTIVATED Jun 4 — Gmail node. Replaced by local contact_sequence.py + LaunchAgent com.boss.email-outreach (6am CT weekdays). |
| Email Outreach (local) | LaunchAgent com.boss.email-outreach | Active — 6am CT weekdays. contact_sequence.py auto (advance + generate + send via Brevo SMTP). |
| Weekly Newsletter | 4BdCIYUMZP3XW2Ah | Active |

### THE WIRE — Intelligence
| Workflow | ID | Status |
|----------|-----|--------|
| ORACLE | 7wFm6CQB3VtoiRb6 | Active — 9am CT daily |
| Morning Text (n8n) | wX6OyZ9UY0Xrbui1 | DEACTIVATED Jun 9 — crashes n8n worker (OOM). Replaced by local script. |
| Morning Text (local) | LaunchAgent com.boss.morning-text | REPLACED Jun 25 by GitHub Actions cloud version. |
| Morning Text (cloud) | GitHub Actions boss-automation | Active — 8am CT weekdays. BosRoss/boss-automation repo. |
| Daily Task List | 5mItIMTXR4Ivh8Dw | Active — 7:05am CT |
| Watchdog (n8n) | Ylf18KkrsZobVvfZ | DEACTIVATED Jun 10. Replaced by local supervisor. Was sending 40+ repeat notifications/day with no dedup. |
| Health Monitor | jcjx0bGhzmaJrI7q | Active — every 2hrs, auto-retries |
| Sunday Optimizer | paLAWtGNpH3Qp3P0 | Active — 10pm CT Sunday |
| System Optimizer | oZi0skDOyF8GU0qn | Active — Sunday 9pm |
| Client Dashboard API | ZDSPwybv85D4cDcX | Active — activated June 1 (webhook: /webhook/client-dashboard) |
| ATLAS Chatbot Proxy | spzEUVpvMnAWvIaA | Active — webhook: /webhook/atlas-chatbot, Claude Haiku, 20 queries/day cap |
| Washington Trainer Proxy | zkQeB1KU4bF2BcvP | Active — webhook: /webhook/washington-trainer, Claude Haiku, power skills scoring |
| BOSS Learn Q&A Proxy | KOgjGilg187svfjC | Active — webhook: /webhook/learn-qa, Claude Haiku, 300 max tokens, 10 queries/day cap client-side (localStorage) |

### THE IRON — Operations
| Workflow | ID | Status |
|----------|-----|--------|
| Post-Call Handler | EGyXul1WqnnshU96 | DEACTIVATED — caused May + June meltdowns (retry storms). See Known Mistake #23. Must add responseMode fix before reactivation. |
| DNC Handler | dLMgggMv986b7SJs | Active |
| Pipeline Cleaner | nqlDzUaXTPJUvI9o | Active |
| Pre-Deploy Test Suite | VgX5r9Id8fBAp9VQ | Active |

### THE FRONTIER — Lead Gen
| Workflow | ID | Status |
|----------|-----|--------|
| Lead Hunter | wMWL3U0JsdP6FO7F | Active — ET + remote, NO Louisiana |
| Yelp Supplement | uR7it8ythev0eqqu | Active |
| Job Monitor | HWQP9Xg2D9T0yWQ1 | Active — Indeed receptionist jobs |
| Review Mining | 09WC0MhYFCiFsT3t | Active — pain-confirmed leads from Google reviews |
| TDLR ET Contractor Leads | MrSpyT5fqnWv0JHw | Active — scored HVAC/plumber/legal |

### FIELD OPS — Boston Personal
| Workflow | ID |
|----------|-----|
| Demo Switch | AWOxxo89nzXz1njH |
| Sales Route Planner | OLnZ83aAv03bK5oq |
| Advisor Post-Call | BxODjSqDgzWNIFg6 |
| JT Pipeline Sync | clhyeqWdXC80W1pR | Active — webhook: /webhook/jt-pipeline-sync, syncs JT dashboard → GitHub jt_report.json |

---

## RETELL AGENTS

| Agent | Number | ID |
|-------|--------|-----|
| Outbound Sales Caller | (903) 483-0168 | agent_6c19e0315cf3dfd1ffa3db63a2 |
| THE BOSS (Voice/Advisor) | (903) 568-8943 | agent_c2003a57424906726c5ef52131 |
| Pipeline Agent | (903) 206-1932 | agent_8e070633763cb961bcc35d6668 |
| Deal Coach | (903) 326-7285 | agent_b5e6182bee7aa111c201197a58 |
| Devil's Advocate Practice | (903) 716-5297 | agent_23b664e7db4a0a89ece384ddcd |
| Naive Customer — Karen | (903) 418-3148 | agent_10b4c07b640ce5953695224cdb |
| Boston Autonomous Agent | (903) 636-1024 | agent_e8fabc128af8d19f663b8e43aa |
| Follow-Up Caller | (903) 560-2317 | agent_d1f1604b4cf25a35060e918fc9 |
| Built by BOSS Sales Caller | (903) 492-0198 | agent_10c6519858eebc75047ee7ab8f |
| Mystery Caller | (903) 601-8008 | agent_1b02f73e8688ccb05043f2d724 |
| Wickham Lawn Care | (972) 314-5057 | agent_6d02eab9ce7293fc7ef932b2cb |
| BOSS Support (24/7 business line) | (903) 522-4459 | agent_2ccbf93129f1b5d505c3669d41 |
| BOSS Junk Removal (demo only) | — | agent_59905e10f9d2ab2b6a77f66a4a |
| Summer Sales Trainer | — | agent_fc53b0ede05f872cad6872bb86 |
| Legal Advisor | — | agent_1009cb72ba155ed30a2de19eed |

**Cold Caller LLM:** llm_76493ead4a0523232683f9605f8e
**Boston Agent LLM:** llm_144978b5e3ceda331d6ed5d40939
**Karen LLM:** llm_4683fa19a8fcef685a95b0edd17e
**Post-call webhook:** `https://jamross.app.n8n.cloud/webhook/retell-post-call`

---

## AUTO-CALLER — NOW ON GITHUB ACTIONS (migrated June 25, 2026)

**Repo:** BosRoss/boss-automation (private)
**Data source of truth:** boss-automation/data/ (committed after each run)
**Secrets:** RETELL_KEY, NTFY_TOPIC (set via GitHub Secrets)

### Protection Layers (auto_caller.py)
1. data/called_numbers.json: tracks every number ever called
2. data/daily_call_count.json: 50/day cap, resets daily
3. data/suppression.json: suppression list
4. 903/430 area codes blocked (East Texas = in-person only)
5. 318/985 area codes blocked (Louisiana = banned)
6. 605/828/361/830/307/406/701 area codes blocked (out of territory)
7. Status check: only "cold", "callback", or "queued"
8. Business hours only: 9am-6pm CT weekdays
9. 1.5s delay between calls (rate limiting)

### Schedule (GitHub Actions cron, UTC)
- 10am CT = `0 15 * * 1-5` (CDT) — 15 calls
- 2pm CT = `0 19 * * 1-5` (CDT) — 15 calls

### Manual trigger
Go to github.com/BosRoss/boss-automation → Actions → Auto Caller → Run workflow.
Inputs: dry_run (bool), max_calls (number, default 15).

### Local version (backup)
```bash
python3 scripts/local_auto_caller.py --dry-run          # Preview without calling
python3 scripts/local_auto_caller.py                    # Live batch (15 max)
```

---

## MORNING TEXT — NOW ON GITHUB ACTIONS (migrated June 25, 2026)

**Repo:** BosRoss/boss-automation (private)
**Schedule:** 8am CT Mon-Fri (`0 13 * * 1-5` UTC)
Reads pipeline data from boss-automation/data/, sends summary via ntfy.

| Component | Location |
|-----------|----------|
| Cloud script | BosRoss/boss-automation/scripts/morning_text.py |
| Cloud workflow | BosRoss/boss-automation/.github/workflows/morning-text.yml |
| Local backup | scripts/morning_text.py |
| Local LaunchAgent | ~/Library/LaunchAgents/com.boss.morning-text.plist (REPLACED) |

## SYSTEM PROTECTION RULES (learned from 2026-05-20 meltdown)

- Webhook triggers: use `responseMode: "responseNode"` with a Respond node (preferred on n8n Cloud — "onReceived" can silently crash, see Known Mistake #51). For external-facing webhooks (Retell, etc.), always respond immediately to prevent retry storms.
- NEVER use Gmail nodes — use ntfy instead (no auth, instant, reliable)
- ntfy.sh is back online (June 2026). ALL scripts migrated back from ntfy.hostux.net → ntfy.sh. ntfy.sh has Firebase Cloud Messaging for reliable phone push; ntfy.hostux.net (community) does not.
- Watchdog ONLY activates workflows, NEVER fires webhooks to trigger them
- Any HTTP node must have timeout ≤ 8000ms
- If n8n execution queue shows 0 running + 30+ new = execution engine down, not a code bug
- Root cause of 2026-05-20 crash: Demo Post-Call (Gmail hang + no onReceived) × Watchdog retry loop = 250 queued executions

## n8n QUEUE MELTDOWN — SECOND INSTANCE (May 2026)

**What happened:** The May 20 meltdown left ~1,200+ Post-Call Handler (EGyXul1WqnnshU96) executions stuck as "new/queued". These can't be deleted via API (return 404). The execution engine is stuck on them — 0 running, queue never drains.

**What was done May 24:** Cleared 2,352 stuck executions via API. Then discovered the REAL blocker: the n8n plan's monthly execution limit was maxed out. Every workflow fails immediately with "Execution limit reached" — nothing runs.

**Resolved:** n8n quota reset June 1 2026. 13/17 workflows reactivated. Queue cleared. System operational since June 1.

**Symptoms of execution limit (for future reference):** `error: "Execution limit reached. Consider upgrading your plan"` in execution data. Fast failures (29-42ms), lastNodeExecuted = "Task Inbox" (webhook), no nodes ran.

**Prevention:** If Post-Call Handler gets a burst of failed calls (Retell retry storm), deactivate it immediately, clear the queue via API, then reactivate with proper timeout settings on all HTTP nodes.

---

## SLASH COMMANDS

- `/status` — live system health check
- `/pipeline` — fire morning text for pipeline snapshot
- `/fire <name>` — trigger any workflow
- `/brief` — full morning briefing on demand
- `/optimize` — full system audit, find stale/broken/redundant
- `/memory` — complete context refresh from all memory files
- `/boss` — simulate what Boston would say about a situation

---

## EXECUTION QUOTA — CRITICAL RULES (learned May 2026)

**The culprit that burned May's quota:** Dashboard API workflow (OqxCL1ZQKu6AlH2j) had a webhook that something external called ~100x/day. That's 3,000 executions/month from one broken workflow. It is PERMANENTLY DEACTIVATED. The dashboard is static HTML on GitHub Pages and never needed n8n.

**June 1 reactivation list** (reactivated after quota reset — historical):
- Ylf18KkrsZobVvfZ — Watchdog — DEACTIVATED Jun 10, replaced by local supervisor
- 8jvr7e9CDZgggXzM — Daily Superniche Targeter (7am CT)
- bQmdVpTFCZfpj39h — Weekly Learning Loop (Sunday 6pm)
- 09WC0MhYFCiFsT3t — Review Miner (weekly)
- pSvTGzBFpSABjrHX — Devil's Advocate Analyzer (webhook)
- ZDSPwybv85D4cDcX — Client Dashboard API (webhook: /webhook/client-dashboard)

**DEACTIVATED (June 9, 2026):**
- UQGW8QuaSLb9Euyh — THE POSSE Auto Caller (n8n) — permanently replaced by local auto-caller. n8n can't reach Retell API.

**PERMANENTLY DEACTIVATED (June 4, 2026 cleanup):**
- T7LdafEdxA19gvjK — Google Places Lead Hunter — spammed ntfy daily with "55 new leads" (same leads every day, no cross-run dedup). Redundant with lead_engine.py.
- WY9QQU8gSSaKO9kD — Cold Email Outreach — permanently dead (Gmail node). Replaced by local contact_sequence.py + LaunchAgent.
- 7CqMm2DR0e6TjFdn — BOSS Junk Removal Tupelo Daily Briefing — dead business, was firing 8am Mon-Sat
- 1X98yaONXo5aSIJI — BOSS Junk Morning Briefing — dead business
- Bp7FXd2Vwf1d3Hpx — BOSS Junk Daily Lead Hunter — dead business
- JnoO5GJTOTtIYQCR — BOSS Junk Removal Tupelo Post-Call Handler — dead business
- o6OWGkMSGbU78xYZ — BOSS Junk Removal Tupelo Job Complete Handler — dead business
- YvRHpzkU5sN4tbvI — BOSS Junk Job Complete → Payment — dead business
- sQ4qkLpSwGF9ZsQ3 — BOSS Junk Post-Call Handler — dead business
- 2BioGPFtSEBZTjbT — Junk Referral Hunter — dead business
- xU6fPZzgEnpFaMzu — Junk Post-Call Handler — dead business
- YZUg8k8iDO5cJxon — Junk Job Complete — dead business

**DEACTIVATED (June 5, 2026):**
- EGyXul1WqnnshU96 — Post-Call Handler — DEACTIVATED. Gmail→ntfy migration done, but retry storm risk remains. See Known Mistake #23. Do NOT reactivate without responseMode fix + error handling.
- WdawdzXwmvfdn8hp — Dashboard Update Agent — redundant, dashboard is static GitHub Pages.
- mp6r9aj8vFImfL01 — THE BRAND Client Success — daily schedule, 0 clients. Reactivate when first client onboards.
- GZg71iwZUs2S3GZC — THE BRAND Client Retention — weekly schedule, 0 clients. Reactivate when first client onboards.
- QuqLyPTvd1GNPW9t — THE BRAND Monthly Invoice — erroring, 0 clients.
- qu61fKteIKpr7dkp — THE BRAND Monthly Report — 0 clients.
- S5r49V64OLsQrFAw — THE BRAND Reseller Network — erroring, 0 clients.
- CxlfRGAhg9ndgSvG — Weekly Client Monitor — 0 clients.
- 1ERjJCirN1PCCwe8 — Warm Lead Follow-Up Sequence — duplicate of VZWvyPVLdB5akBom.

**NEVER reactivate:** OqxCL1ZQKu6AlH2j (Dashboard API) — permanently dead

**Real monthly budget (corrected June 5):**
~750 executions/month after deactivating 0-client THE BRAND workflows + duplicate Follow-Up + ghost Post-Call Handler webhook bleed.
Buffer: ~1,750 executions for growth.
June quota already burned: ~222 (Post-Call Handler) + ~60 (Watchdog errors) before fixes.

## AUTONOMOUS PIPELINE WORKFLOWS (built May 2026)

| Workflow | ID | Trigger |
|----------|-----|---------|
| Morning Brief | TtbV6mhhRnLhQCv3 | 7:05am CT Mon-Fri + webhook: send-morning-brief |
| Hot Lead Handler | kGJ7aDQmp3MgiPWI | webhook: hot-lead-detected |
| Auto-Builder (New Client) | VIJXn2fKDANAsiDX | webhook: new-client-paid |
| Warm Lead Follow-Up | VZWvyPVLdB5akBom | 11am CT Mon-Fri + webhook: run-followup |
| Weekly Client Monitor | CxlfRGAhg9ndgSvG | Monday 6am CT |
| Onboarding Text Drip | dOgHMx9jqpl6irc0 | webhook: client-onboarding-start |
| Pipeline Sync | FV413faAXiMk1CiY | webhook: pipeline-sync — receives leads from lead_engine, writes to Pipeline Sheet |
| Post Generator | z1024FpsXB1HySqU | webhook: generate-partner-posts — logs BPP post generation, calls Claude |
| Client Onboard Form | jFLbL76enmJodPmB | webhook: client-onboard — receives onboard.html submissions, ntfy alert |
| BPP Auto-Onboard | 2Ad3K3Fl2vKw8tl7 | webhook: partner-auto-onboard — fires from command.html on APPROVE, 22hr Wait, ntfy SMS deep link |

**How Boston triggers things:**
- Someone pays → `python3 boss_command.py paid "Name" hvac "City ST" starter`
- Great call → `python3 boss_command.py hot "Name" 6015551234 "notes"`
- Check status → `python3 boss_command.py status`
- Find targets → `python3 boss_command.py targets`
- Analyze a biz → `python3 boss_command.py analyze hvac "City ST"`
- Email batch → `python3 boss_command.py sequence generate`
- Send emails → `python3 boss_command.py send`
- Sequence status → `python3 boss_command.py sequence status`
- Partner revenue → `python3 boss_command.py partners`
- Push leads to caller → `python3 boss_command.py sync`
- Pull call outcomes → `python3 boss_command.py outcomes`
- Ops dashboard → `python3 boss_command.py ops`
- Send emails → `python3 boss_command.py send`
- Import scraped leads → `python3 boss_command.py ingest`
- Post to social → `python3 boss_command.py social` (or social preview/profiles/status/queue)

All 6 workflows reactivated June 1 (n8n quota reset). Active since then.

## JUNE 1 2026 REACTIVATION RESULTS

n8n quota reset. Ran activate_june1.py: 13/17 workflows reactivated. 4 failed:
- 3 Laurel MS junk workflows (dead market — correct to leave dead)
- 1 System Optimizer webhook conflict (non-critical, Sunday-only)

ATLAS healthy: 29 sources, last scan 2:49 PM CT.
Lead engine ACTIVE: $1.89/$300 spent, 59 queries, daily/weekly caps enforced.
ATLAS chatbot live at bosssystems.co/atlas.html → ASK tab.
Pipeline guide saved at BOSS_HQ/PIPELINE_GUIDE.md.
Mobile menu + client clarity pushed to GitHub.

## SYSTEM SUPERVISOR (built June 6, updated June 10)

Auto-monitoring daemon. Checks all systems every 30 minutes, fixes issues instantly, only notifies on changes. Replaced the n8n Watchdog (Ylf18KkrsZobVvfZ) which was sending 40+ repeat notifications per day.

### Components
| Component | Location |
|-----------|----------|
| Supervisor Script | scripts/supervisor.py |
| Runtime Copy | ~/Library/Application Support/BOSS/supervisor.py |
| LaunchAgent | ~/Library/LaunchAgents/com.boss.supervisor.plist |
| Log | atlas_data/supervisor_log.json (rolling 100 entries) |
| State (dedup) | atlas_data/supervisor_state.json |

### What It Checks
1. **11 critical n8n workflows** (Auto Caller, Morning Text, Watchdog removed). Reactivates if offline. Checks NEVER_REACTIVATE before touching anything.
2. **Failed execution monitoring**. Alerts if any critical workflow has 3+ failures in the last hour.
3. **7 LaunchAgents**. Verifies all loaded, auto-reloads if missing.
4. **Quant sandbox**. Checks forward_log freshness (48h), re-runs if stale and not paused.
5. **ATLAS**. Checks last_scan age, re-runs if stale.
6. **n8n quota**. Catches limit errors from the API.

### Notification Rules (fixed June 10)
- State tracked between runs in supervisor_state.json
- Only notifies on NEW issues (first seen) and RESOLVED issues (was broken, now fixed)
- Never repeats the same alert across cycles
- Plain English format, no AI grammar (no colons, no em dashes)
- Self-heals first, notifies after

---

## BOSTON AGENT — AUTONOMOUS DECISION SYSTEM (built May 2026)

The business can now run without Boston for routine tasks. Architecture:

### Components

| Component | Location | Purpose |
|-----------|----------|---------|
| Decision Framework | BOSS_HQ/BOSTON_DECISION_FRAMEWORK.md | How Boston thinks — agent's constitution |
| BOSS AGENT Dispatch | n8n: aUP3DdEvCLV4qPSb | Webhook router: auto-execute or alert based on $50 threshold |
| Nightly Patrol | n8n: YXf6Bb4fOaexFxNt | Midnight CT: dispatches system health + fix tasks |
| Daemon | LaunchAgent: com.boss.agent-daemon | Runs 24/7 on Boston's Mac, executes Claude Code tasks |
| Boston Agent (voice) | Retell: agent_e8fabc128af8d19f663b8e43aa | Voice interface to queue tasks (needs phone number) |

### How tasks flow

1. Source sends POST to `https://jamross.app.n8n.cloud/webhook/boston-agent`
   Body: `{"task": "...", "impact_dollars": 25, "irreversible": false, "source": "..."}`
2. BOSS AGENT Dispatch evaluates: under $50 + reversible → posts to ntfy.sh `bossai-agent-tasks`
3. Daemon on Boston's Mac refuses any task without a valid signature (see `is_signed` in `agent_daemon.py`), then runs `claude -p "task"` with permission checks on. The Dispatch workflow does not sign tasks yet, so the daemon refuses everything until it does.
4. Claude Code executes it (reads files, runs scripts, calls APIs)
5. Result sent to ntfy `bossai-bostonrossall-alerts`

### Daemon details
- Runs as LaunchAgent (auto-starts on login, auto-restarts if crashed)
- Logs: `~/Library/Application Support/BOSS/daemon.log`
- Task log: `~/Library/Application Support/BOSS/log.json`
- ntfy server: ntfy.sh (migrated back June 1 2026 — ntfy.sh is back online with Firebase push)
- ntfy tasks topic: `bossai-agent-tasks`
- Source files: `~/Library/Application Support/BOSS/agent_daemon.py`
  (canonical: `BOSS_HQ/scripts/agent_daemon.py`)

### Autonomy rules
- Under $50 impact + reversible → act immediately, ntfy after
- Over $50 or irreversible → ntfy alert with recommendation, wait for Boston's OK
- Always log every action to daemon log

---

## SAFEGUARD RULES — READ BEFORE TOUCHING ANYTHING LIVE

### Before editing any Retell agent or n8n workflow:
```
cd ~/Desktop/BOSS_HQ && source scripts/config.sh && python3 scripts/backup.py "pre-[description]"
```

### Backup storage:
- Snapshots: `~/Desktop/BOSS_HQ/backups/snapshot_YYYYMMDD_HHMMSS.json`
- Latest pointer: `~/Desktop/BOSS_HQ/backups/latest.json`
- List: `python3 scripts/backup.py list`
- Check drift: `python3 scripts/backup.py check`
- Restore: `python3 scripts/backup.py restore [snapshot_id]`

### Live business protections:
- NEVER edit a Retell agent mid-call (check call status first)
- NEVER change n8n webhook paths on active workflows (breaks all integrations)
- NEVER deactivate a partner's agent without Boston's explicit OK
- Test ALL changes on a dummy agent first if prompt is significantly rewritten
- Partner businesses have real clients — any downtime = real revenue loss

### Partner business agents (DO NOT TOUCH without backup first):
- junk_laurel_ms: agent_59905e10f9d2ab2b6a77f66a4a
- Any agents created by business_builder.py for BPP partners

---

