> Moved word for word from CLAUDE.md on 2026-12-26. Last checked against live systems 2026-07-03, so confirm any status, price or ID before relying on it. If this file and CLAUDE.md disagree, CLAUDE.md wins.

## ATLAS QUANT RESEARCH SANDBOX — PERMANENT RULES (built June 1, 2026)

### ABSOLUTE CONSTRAINT
PAPER/SIMULATION ONLY. No broker API, no exchange connection, no real money, EVER. `_SIMULATION_ONLY = True` cannot be overridden (raises SystemExit, not assert).

### PHILOSOPHY
Default verdict for every strategy: NOISE. A strategy must clear pre-registration, out-of-sample validation, Deflated Sharpe correction, Monte Carlo percentile (>95th of 100 random strategies), AND forward paper-trading before being considered "promising." 0 survivors is the expected honest outcome.

### EXPERT PANEL (1 round, 5 agents)
R1 avg 56.0 (Quant Researcher 66, Data-Snooping 62, Leakage 22, EMH Skeptic 78, Red-Team 52). 17+ fixes applied. Remaining gaps are architectural (need daily price snapshots for true PIT, need signal accumulation over months).

### QUANT SANDBOX FILES
| Component | Location |
|-----------|----------|
| Engine | scripts/quant_sandbox.py |
| Price Cache | atlas_data/quant/price_cache.json |
| Signal History | atlas_data/quant/signal_history.json |
| Pre-Registration | atlas_data/quant/pre_registration.json |
| Backtest Results | atlas_data/quant/backtest_results.json |
| Forward Log | atlas_data/quant/forward_log.json |
| Research Journal | atlas_data/quant/research_journal.json |
| Kill Switch | atlas_data/quant/quant_state.json |
| Dashboard | bosssystems.co/quant.html |
| Dashboard Data | quant_report.json (GitHub) |
| LaunchAgent | ~/Library/LaunchAgents/com.boss.quant-sandbox.plist |
| Wrapper | ~/Library/Application Support/BOSS/run_quant.sh |

### QUANT COMMANDS
```bash
python3 boss_command.py quant pause     # Kill switch ON
python3 boss_command.py quant resume    # Kill switch OFF
python3 boss_command.py quant status    # Show state + results
python3 quant_sandbox.py run            # Full pipeline
python3 quant_sandbox.py forward        # Log today's forward predictions
python3 quant_sandbox.py status         # Show sandbox state
python3 quant_sandbox.py journal        # Print research journal
python3 quant_sandbox.py export         # Push dashboard data
python3 quant_sandbox.py pause          # Kill switch ON
python3 quant_sandbox.py resume         # Kill switch OFF
```

---

## ATLAS — AUTONOMOUS INTELLIGENCE SYSTEM (built May 2026)

Global intelligence-gathering system v2. 17+ data sources, geopolitical intel KB (military bases, nuclear sites, conflict zones), anomaly detection, ADS-B aircraft tracking, prediction markets. Runs autonomously on Boston's Mac via LaunchAgent.

### STANDING RULE — ATLAS INTELLIGENCE STANDARD

Follow this every time you touch atlas.py, the data sources, or atlas.html:

1. **Never stop at the surface signal.** The first thing a source returns is a lead, not the finding. Dig into what's behind it.
2. **Pull every source you can reach.** Reddit RSS, NOAA, NASA EONET, ISS, Polymarket, HN, BBC/TechCrunch, USGS — that's the floor, not the ceiling. If a free public feed exists that adds signal, wire it in.
3. **Be like water.** If a source is rate-limited, down, or blocked, find another path — different endpoint, RSS vs API, cached/archived version, a parallel source that reports the same event. Don't drop a data category because one feed failed.
4. **Cross-reference everything.** When two sources cover the same event, fuse them. When they disagree, that gap is intelligence — flag it.
5. **Connect the dots.** Don't just list events. ATLAS should surface WHY something matters and what it connects to. Raw feeds in, synthesized intelligence out.
6. **Generate ATLAS assessments.** Don't just relay Polymarket odds. Use all ingested data to form ATLAS's own predictions and opportunity assessments. What does the combined picture say? What business opportunities does it create?
7. **Every scan should go deeper than the last.** "Here's what the feeds returned" is not intelligence — dig until you've got the full picture, then report what you found AND what you couldn't reach and why.

### Components

| Component | Location | Purpose |
|-----------|----------|---------|
| ATLAS Engine | BOSS_HQ/scripts/atlas.py | Intelligence gathering + synthesis (~1,400 lines) |
| Intel KB | BOSS_HQ/scripts/atlas_intel.py | Military bases, nuclear sites, chokepoints, anomaly assessment (679 lines) |
| ATLAS Dashboard | bosssystems.co/atlas.html | Interactive world map + anomaly display (Leaflet) |
| ATLAS Power Control | BOSS_HQ/scripts/atlas_power.py | Change scan frequency |
| LaunchAgent | ~/Library/LaunchAgents/com.boss.atlas.plist | macOS cron — runs python3 directly with env vars |
| Config | BOSS_HQ/atlas_data/config.json | Power level, run stats |
| Reports | BOSS_HQ/atlas_data/latest.json | Latest scan report |
| Log | BOSS_HQ/atlas_data/atlas.log | All scan activity |

### Data Sources (expanding — this is the floor, not the ceiling)

| Source | What | Power Level |
|--------|------|-------------|
| USGS Earthquakes | Global seismic events, nuclear test detection | SLEEP+ |
| NOAA Weather (7 states) | Heat/storm/freeze alerts → business opportunities | SLEEP+ |
| NASA EONET | Satellite natural events | SLEEP+ |
| ISS Position | Real-time satellite tracking | SLEEP+ |
| Polymarket | Prediction market odds (geopolitical, economic) | SLEEP+ |
| Manifold Markets | Community prediction markets | IDLE+ |
| Metaculus | Forecasting questions (RSS) | IDLE+ |
| GDELT 2.0 | Global news: conflict, disaster, economic (3 categories) | IDLE+ |
| **Congress.gov** | **US bills, votes, legislative activity (SAVE Act, etc.)** | **SLEEP+** |
| Reddit (45+ subreddits) | Pain signals + politics + law + international business signals | IDLE+ |
| Hacker News | Tech/AI stories | IDLE+ |
| RSS Feeds (BBC, TechCrunch) | AI/business/competitor news | IDLE+ |
| FRED Economic Data | Federal Reserve economic indicators | IDLE+ |
| GovInfo | US government publications | IDLE+ |
| **Telegram OSINT** | **6 channels: OSINTdefender, ClashReport, IntelSlava, MiddleEastObserver, BellumActa, WarMonitor — 5-30min ahead of MSM** | **IDLE+** |
| **Financial Futures** | **Oil/Gold/VIX/NatGas/Treasury/Silver via yfinance — spike detection (>3% = geopolitical event)** | **IDLE+** |
| **NASA FIRMS** | **Satellite fire/explosion detection in conflict zones (Middle East, Ukraine, E.Africa, Taiwan Strait)** | **IDLE+** |
| ADS-B Aircraft | Military/government aircraft tracking | ACTIVE+ |
| Wikipedia Edit Storms | Information warfare / breaking news detection | ACTIVE+ |
| Safecast Radiation | Citizen science radiation monitoring | ACTIVE+ |
| CREST Intelligence | Declassified intelligence documents | ACTIVE+ |

### Power Levels (Auto-Scheduled)

Power is now auto-scheduled by atlas.py — no manual intervention needed:
- **SURGE** runs automatically at 6am CT and 6pm CT (12-hour cycle)
- **ACTIVE** runs every 2 hours in between
- LaunchAgent fires every 2 hours; atlas.py checks CT time and sets power accordingly

| Level | Sources | When |
|-------|---------|------|
| ACTIVE | All 40+ sources + deep analysis | Every 2 hours (default) |
| SURGE | Maximum depth, all 45+ sources | 6am CT and 6pm CT (auto) |

Manual override still works: `python3 scripts/atlas_power.py SURGE`

### Archive & Knowledge Base

- Dashboard shows only items from the last **48 hours** (older items drop off display)
- All reports archived to `atlas_data/archive/atlas_YYYYMMDD_HHMMSS.json` (30-day retention)
- Rolling knowledge base at `atlas_data/knowledge_base.json` (90-day retention, deduped)
- Almanac dashboard at `bosssystems.co/almanac.html` reads from knowledge base
- Source timeout: 120s per source — no single source can hang the entire scan

### Commands

```bash
python3 scripts/atlas.py                    # Run at current power level
python3 scripts/atlas.py --power ACTIVE     # Run at specific level
python3 scripts/atlas.py --status           # Show status without scanning
python3 scripts/atlas.py --deploy           # Push report to GitHub
python3 scripts/atlas.py --scan-and-deploy  # Scan + push (used by cron)
```

### Dashboard

Live at: bosssystems.co/atlas.html
Color theme: United Nations Blue (#4B92DB)
Data source: https://raw.githubusercontent.com/BosRoss/bosssystems.co/main/atlas_report.json

### Business Opportunity Detection

ATLAS doesn't just report events — it identifies business opportunities from intelligence:
- Weather events → service business demand (HVAC, roofing, plumbing, restoration)
- Economic shifts → new markets, pricing opportunities
- Competitor failures → market gaps to fill
- Regional pain signals → specific prospects to target
- Global trends → new product/service ideas

---

