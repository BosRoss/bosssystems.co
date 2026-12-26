> Moved word for word from CLAUDE.md on 2026-12-26. Last checked against live systems 2026-07-03, so confirm any status, price or ID before relying on it. If this file and CLAUDE.md disagree, CLAUDE.md wins.

## SOCIAL MACHINE — PERMANENT RULES (built June 5, 2026)

### WHAT IT IS
8-layer self-optimizing social media engine. Two audiences (BOSS + BPP), three platforms (Facebook, Instagram, TikTok), AI-generated platform-native content, Thompson sampling bandit for pattern optimization, brand safety gate, $2/day spend cap.

### FILES
| Component | Location |
|-----------|----------|
| Social Machine | scripts/social_machine.py |
| Dashboard | bosssystems.co/social.html |
| Dashboard Data | social_report.json (GitHub) |
| Post Log | social_posts.json (GitHub) |
| Old Poster (backup) | scripts/social_poster.py.backup_20260605 |
| LaunchAgent | ~/Library/LaunchAgents/com.boss.social-poster.plist |
| Data Dir | atlas_data/social/ |
| Images | atlas_data/social/images/ |
| Pending Queue | atlas_data/social/pending/ |

### 8 LAYERS
1. **Measurement (L1)**: 2026 ranking signals — sends=15x, saves=5x, comments=3x vs likes. Manual logging via CLI.
2. **Content Engine (L2)**: Claude Haiku generates platform-native content per audience. Banned word rejection + regeneration. Never repeats.
3. **Visual Gen (L3)**: Pillow branded images (#080808 bg, #C9A84C gold). Auto-upload to GitHub as CDN.
4. **Experimentation (L4)**: Thompson sampling (Beta distribution) on 8 content patterns. Reward flows from engagement metrics.
5. **Integration (L5)**: Logs to marketing_engine.py attribution ("social_organic") and content log. Post log pushed to GitHub.
6. **Conversion (L6)**: Engager tracking → score threshold (5+) → ntfy alert + pipeline-sync webhook push.
7. **Early Engage (L7)**: ntfy "Engage NOW" notification on every post for the 20-minute algorithm window.
8. **Brand Safety (L8)**: Approval gate for first 7 clean days → autonomous. 10% random re-gate in autonomous mode. Kill switch. 48h auto-expiry on pending posts.

### COMMANDS
```bash
python3 boss_command.py social               # Generate + gate + schedule
python3 boss_command.py social preview        # Preview without scheduling
python3 boss_command.py social profiles       # List Buffer channels
python3 boss_command.py social status         # Full machine status
python3 boss_command.py social queue          # Show Buffer queue
python3 boss_command.py social approve [id]   # Approve pending post(s)
python3 boss_command.py social reject <id>    # Reject pending post
python3 boss_command.py social log <id> <m> <v>  # Log engagement metric
python3 boss_command.py social analytics      # Show engagement report
python3 boss_command.py social bandit         # Show bandit report
python3 boss_command.py social gate on|off|kill|resume  # Control brand safety
python3 boss_command.py social dashboard      # Export dashboard data
python3 boss_command.py social engager <user> <platform> <action> [audience]
python3 boss_command.py social honesty        # Platform capability report
```

### CONTENT RULES
- NEVER use banned words: AI, artificial intelligence, automate, automation, workflow, optimize, optimization, streamline, leverage, synergy, platform, solution, digital transformation, cutting-edge, state-of-the-art
- Content rejected (not stripped) if banned word detected — regenerated cleanly
- URLs whitelist: only bosssystems.co domains allowed
- Min 20 chars, max 500 chars enforced post-generation
- BPP content must include income disclaimer: *Results vary.*

### 2026 SOCIAL MEDIA RANKING SIGNALS
- Instagram: DM shares/sends worth 15x a like. Saves 5x. Watch time > likes.
- TikTok: Completion rate > everything. Watch time, shares, stitches. Static images get buried.
- Facebook: Comments > shares > reactions. Meaningful interactions.
- General: First 20 minutes after posting determines algorithmic reach.

### PLATFORM HONESTY
- Facebook: FULL AUTO (text + optional images)
- Instagram: FULL AUTO with images (Pillow → GitHub → Buffer)
- TikTok: PARTIAL — images work but video gets 10x reach. Real growth needs Boston recording clips.
- Analytics: Manual logging only. Buffer API is posting-only. Meta Graph API integration needed for auto-pull.

### EXPERT PANEL (R1)
Growth Strategist 82, Benchmark 70, Red Teamer 38 (pre-fix). Avg: 63.3 pre-fix.
Post-fix improvements: timeouts corrected (seconds not ms), content validation added, 10% autonomous re-gate, pending expiry, spend pruning, pipeline webhook for hot engagers, CLI `engager` command added.
Remaining gaps (architectural, not code): automated analytics (Meta Graph API), video pipeline for TikTok, carousel/Stories support.

---

## MARKETING MACHINE — PERMANENT RULES (built June 2, 2026)

### WHAT IT IS
Two-audience marketing system: Audience A (local service businesses → $50/mo phone answering) and Audience B (anyone wanting to start a business → BOSS Partnership Program, 80/20 split).

### FILES
| Component | Location |
|-----------|----------|
| Research Brief | research/marketing_brief.md |
| BOSS Messaging | marketing/messaging_boss.md |
| BPP Messaging | marketing/messaging_bpp.md |
| BOSS Channel Sequence | marketing/channel_sequence_boss.md |
| BPP Channel Sequence | marketing/channel_sequence_bpp.md |
| Demo Playbook | marketing/demo_playbook.md |
| Marketing Engine | scripts/marketing_engine.py |
| Build Log | BUILD_LOG_MARKETING.md |
| Parent Page | bosssystems.co/parents.html |
| Privacy Policy | bosssystems.co/privacy.html |

### COMMANDS
```bash
python3 boss_command.py marketing pause      # Kill switch ON
python3 boss_command.py marketing resume     # Kill switch OFF
python3 boss_command.py marketing status     # Show state
python3 scripts/marketing_engine.py content boss|bpp  # Generate content
python3 scripts/marketing_engine.py referral ask|add|convert|status
python3 scripts/marketing_engine.py ab create|record|report|winner
python3 scripts/marketing_engine.py attribute log|report|journey
python3 scripts/marketing_engine.py export   # Push to GitHub
```

### MARKETING RULES
1. NEVER use banned words in BOSS messaging: AI, automate, workflow, optimize, streamline, leverage, synergy, platform, solution, digital transformation, cutting-edge, state-of-the-art
2. All stats standardized: 27% unanswered + 93% never call back. No other percentages.
3. All partner earnings: post-cost, post-split numbers ($450-$750/week junk removal, not $1,500-$3,500)
4. No fabricated testimonials — all stories labeled as illustrative until real clients exist
5. Parent approval required before activating ANY partner under 18 — no exceptions
6. Direct voice for BPP audience: real, no hustle-culture, no "entrepreneur/grind/boss babe"
7. CAN-SPAM footer on every email: physical address + unsubscribe
8. Income disclaimer on every BPP message with earnings projections

### EXPERT PANEL RESULTS
R2 avg 72.2 (R1 was 57.2). Copywriter 92, Psychologist 82, GTM 82, Growth 73, Deliverability 52, Red-Team 52. Remaining gaps are business-level (no LLC, no email infra, no clients). Code-side work is complete.

---

