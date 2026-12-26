> Moved word for word from CLAUDE.md on 2026-12-26. Last checked against live systems 2026-07-03, so confirm any status, price or ID before relying on it. If this file and CLAUDE.md disagree, CLAUDE.md wins.

## BOSS LEARN — Partnership Program Business Training (built June 1, 2026)

Free business training tool for BOSS Partnership Program members. Single HTML file, no backend except Q&A webhook.

| Component | Location |
|-----------|----------|
| Learn Tool | bosssystems.co/learn-business.html |
| Source | BOSS_HQ/website/learn-business.html |
| Q&A Webhook | /webhook/learn-qa (n8n, needs creation) |
| Kill Switch | localStorage `learn_killed` + `?admin` URL param → window.prompt() → key via atob, sessionStorage auth |
| Linked From | summer.html (Step 3 of "After You Apply") |

**Features:** Quiz (11 businesses, 4 learning styles, 3 depths, 3 paces), pre-generated field-specific courses (pricing/equipment/season/mistakes/upsells per business), 10 general ownership lessons (including safety/insurance), progress persistence (localStorage), Q&A with 10/day cap, admin kill switch.

**Expert Panel Results (R8 final, 8 rounds):** Instructional Designer 83, Teen Engagement 77, Small Business Owner 94, Field Expert 93, Red Teamer 71. Average 83.6. 3/5 at 90+. Content quality A-grade (SBO 94, FE 93). Remaining gaps architectural (no backend, single-file). Fixes applied: XSS patched (textContent), rate limit moved to localStorage, personal phone removed, "Optional" badge reframed, fake "Watch videos" replaced with YouTube links, pace question implemented, progress marks on close not open, insurance/safety lesson added, light demolition upsell removed, pool safety added, heat safety added, disclaimer added, factual errors corrected, input length capped, duplicate HTML tag fixed.

**n8n Webhook Spec (learn-qa):** Clone ATLAS Chatbot Proxy pattern. Webhook trigger → Claude Haiku → respond. System prompt: "You are a business advisor for new business owners. Answer questions about running a [business type] business. Keep answers under 150 words, practical, specific to small-town America. Never give legal or medical advice — tell them to ask a professional." Server-side IP rate limit: 20 requests/day/IP.


## WASHINGTON SKILLS TRAINER (built June 3, 2026)

Personal training tool teaching 12 Washington power skills (coalition building, horse-trading, favor economy, reading power, framing/persuasion, process/timing, managing factions, strategic credit, long game, face-saving, strategic leak, strategic ambiguity) — stripped of politics, reskinned to Boston's world (AI business, HVAC sales, East Texas contractors).

| Component | Location |
|-----------|----------|
| Trainer | washington_trainer/trainer.html |
| Research | washington_trainer/research.json |
| Build Log | washington_trainer/BUILD_LOG.md |

**Features:** 16 domain questions, 6 skill baselines, 8 live scenarios with AI opponents (webhook) + fallback arrays, SM-2 spaced repetition, 4-axis coaching (overall/strategy/relationship/EQ), Voss/Cialdini/Kahneman integration, integrity system (durable/neutral/mixed/burns), reputation gates, Quick Recall with self-rating, bridge activities with reflection, interleaving nudges, difficulty scaling on replays.

**Webhook:** Optional n8n proxy at /webhook/washington-trainer (Claude Haiku). Works fully offline with fallback scoring.

**Expert Panel (R7, 7 rounds):** WO 92, NE 88, OSINT 87, RT 86, ID 82. Avg 87.0. 90+ NOT achievable — architectural ceiling (no backend, single-file HTML). Content quality A-grade (WO 92).
