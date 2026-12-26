> Moved word for word from CLAUDE.md on 2026-12-26. Last checked against live systems 2026-07-03, so confirm any status, price or ID before relying on it. If this file and CLAUDE.md disagree, CLAUDE.md wins.

## COLD CALLER CURRENT SCRIPT (key points — updated June 9)
- Opens with question about THEIR business: "When you're out on a job and a call comes in, what happens to it?"
- AI disclosure upfront: "This is an AI calling on behalf of BOSS Systems"
- Does NOT mention Boston by name or give personal number
- Two close paths: self-service (text analysis link) or guided (schedule team call)
- Never tries to close the sale — qualifies and routes
- Business line for questions: 903-522-4459
- Analysis link: bosssystems.co/analyze → bosssystems.co/onboard.html

---

## VOICE SETTINGS (updated June 9)
All agents use ElevenLabs eleven_v3 (newest, most human model).
- Male agents: 11labs-Nico (outbound callers, advisors)
- Female agents: 11labs-Grace (receptionist/inbound), 11labs-Hailey (mystery caller)
- Settings: backchannel on, dynamic voice speed, voice_temperature 0.7, speed 0.95
- Fallback voices set (Cartesia/MiniMax cross-provider)
- business_builder.py auto-applies these to all new agents

---

## CLIENT ONBOARDING FORM (built June 9)
bosssystems.co/onboard.html — 6-step form for custom AI setup.
Collects: tone, greeting, hours, services, Q&A (owner's exact words), never-say rules, scheduling, special notes.
Submits to /webhook/client-onboard (n8n, needs creation) + ntfy alert.
Linked from: analyze.html "GET STARTED" and index.html BOSS Build card.

**Build with form data:**
```bash
python3 business_builder.py "hvac" "McKinney TX" --onboard path/to/onboard_data.json
```

## LEAD QUALITY TIERS
- Tier 1: HVAC, plumber, electrician, roofer, law firm (missed call = $400-2500+)
- Tier 2: Auto repair, dental, pest control
- BANNED: Salons, barbershops, pet groomers, massage, Louisiana

---

## MARKET INTELLIGENCE (Researched May 2026)

### The Avoca Gap — Boston's Entire Opportunity
- Avoca AI: $1B valuation, $125M raised, does AI receptionists for service businesses
- Avoca charges $1,000-$3,000/month and only serves operators with $3M+ revenue on ServiceTitan
- Boston charges $50/month and serves solo operators in small towns
- This gap is verified, documented, and left open intentionally by Avoca (they're going upmarket)

### Verified Market Numbers
- 27% of inbound calls to small service businesses go unanswered
- 93% of callers don't call back after voicemail — they go to the next number
- 78% of customers buy from the first business that responds
- AI answering delivers 18% average revenue lift in year 1
- East Texas dump fees: $44/ton (cheapest in US) — advantage for Boston's own junk removal

### Niche Priority (Updated)
HVAC is now #1 — 40-60% gross margins, $400-2,500 per missed call value, peak season May-August
Pitch to HVAC owners RIGHT NOW: "I called you as a customer and got voicemail. Someone else got that $1,500 AC job."

### Competitor Pricing (For Sales Pitch Framing)
- Smith.ai AI: $95-$270/month | Human: $292-$500/month (overages: $2.40/call)
- Ruby Receptionist: $250-$720/month (per-minute billing — causes churn via bill shock)
- PATLive: $250-$720/month (75-200 min included)
- Avoca (enterprise): $1,000-$3,000/month ($3M+ revenue operators only)
- Dialzara: $29/month inbound only (real price floor — undercuts BOSS on sticker price, but inbound-only)
- My AI Front Desk: $65/month
- BOSS Systems: $50/month flat — NO overages, NO surprises, NO contracts

### The Pitch That Closes (memorize this sequence)
1. STORY: "When your phone goes to voicemail, 85% of those people never call back. They call the next number."
2. NUMBER: "At 3 missed calls a week at $650 average, that's $101,400 a year walking out the door."
3. CLOSE: "BOSS answers every call for $50 a month. Ruby costs $250. Both answer calls. One costs 5x more."
4. RISK: "Try it 30 days. If it doesn't pay for itself in the first month, cancel."

### Missed Call Stats (Use These in Every Pitch)
- 62% of contractor calls go unanswered
- 85% of voicemail callers never call back — they call the next number
- 78% of customers buy from the first business that answers
- HVAC: loses $88,400-$177K/year to missed calls (conservative)
- Peak HVAC season (May-Aug): 71% of calls go unanswered
- 5-minute response = 21x conversion rate vs. 30-minute delay
- At 30 minutes: 79% of leads already moved to a competitor

### Why Ruby/PATLive Customers Cancel (Sales Angle)
Top reason: BILL SHOCK from per-minute overages. Spouse reviews the $720 bill and kills the subscription.
BOSS angle: "Our competitors charge by the minute. You get a surprise bill every month. We charge $50. That's it."

## DEVIL'S ADVOCATE TRAINING SYSTEM

**Agent:** agent_23b664e7db4a0a89ece384ddcd  
**Number:** (903) 716-5297  
**Purpose:** Simulates a real skeptical Southern business owner — Busy Bobby, Skeptical Sharon, Defensive Dale, Price-First Pete, or Almost-Interested Annie. Randomly picks a persona each call.  
**After every call:** Claude analyzes the transcript and ntfy's Boston what worked, what failed, the exact line to fix, and a 1-10 score.  
**Use:** Boston calls (903) 568-8943 to practice. The AI sales caller can also be pointed at this number for automated practice runs.

