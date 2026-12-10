# Narrative Structures Reference

The structure you choose determines whether the presentation is persuasive or merely informative. Choose based on the audience + outcome combination, not personal preference.

> **Core principle:** The audience is the hero. The speaker is the mentor. Every structure below is designed to take the hero on a journey, not to showcase the speaker.

---

## The Audience as Hero — The Foundation of All Structure

Most business presentations fail because of "me-ness" — they start with the company's history, the team's achievements, the product's features. But the audience doesn't care about you. They care about themselves.

**The hero's journey applied to presentations:**
1. The audience (hero) starts in their current ordinary state
2. They encounter a challenge or opportunity that disrupts the status quo (your problem statement)
3. They face trials and roadblocks (why current approaches fail)
4. A mentor appears with a guide and tools (your solution or recommendation)
5. They emerge transformed (the future state you're offering them)

**Every structure below is a version of this journey.** Frame the presentation from the audience's perspective: what do *they* gain, what problem does *this solve for them*, how does *their world change*.

---

## Structure 1: Pyramid Principle (McKinsey / MBB)

**Best for:** Executive presentations, board updates, consulting deliverables, anyone who is time-poor and decision-focused.

**Core logic:** State the conclusion upfront. Support it with 3–5 MECE (Mutually Exclusive, Collectively Exhaustive) arguments. Each argument is backed by evidence. The audience can stop listening once they've heard the main point; those who need convincing read the support.

**MECE Rule:** Arguments must not overlap, and together they must cover the complete case — no gaps, no redundancy.

**Pyramid structure:**
```
[GOVERNING THOUGHT — the single recommendation or finding]
    ├── Pillar 1 argument → [Evidence A] [Evidence B]
    ├── Pillar 2 argument → [Evidence C] [Evidence D]
    └── Pillar 3 argument → [Evidence E] [Evidence F]
```

**Slide sequence:**
1. Title + one-line situation statement
2. **Governing Thought slide** — the recommendation/finding stated plainly, no hedging
3. Executive Summary — the 3 pillars that support it, in one slide
4. Pillar 1 slide (with evidence)
5. Pillar 2 slide (with evidence)
6. Pillar 3 slide (with evidence)
7. Recommendation / Next Steps

**Vertical flow rule:** Every slide title is an action sentence with a verb. Reading only the titles should narrate the complete argument.

**Horizontal flow rule:** Each slide answers the question raised by the previous one.

---

## Structure 2: Problem–Solution–Transformation (Duarte Sparkline)

**Best for:** Change management, product pitches, keynotes, any presentation meant to inspire action or shift behavior.

**Core logic:** Alternate between "what is" (painful present) and "what could be" (compelling future) to create narrative tension. The audience is pulled toward resolution — the transformation you're offering.

**Narrative rhythm:**
```
[What Is — low] → [What Could Be — high] → [What Is — low] → [What Could Be — high] → [New Bliss]
```

**Slide sequence:**
1. **Hook / Title** — grab attention; make the stakes clear
2. **What Is** — paint the current reality with empathy (their pain, their friction, their missed opportunity)
3. **Why Now** — what makes this the critical moment? (market shift, new technology, regulatory change, competitive threat)
4. **What Could Be** — the compelling future state if they act
5. **The Gap** — quantify the distance between now and then; make the cost of inaction visible
6. **The Solution** — how you close the gap; why this approach over alternatives
7. **The Path** — concrete steps, timeline, what they need to do
8. **Call to Action** — the specific ask from this specific audience

**Emotional arc:** tension → hope → credibility → resolve → action

---

## Structure 3: Sequoia / YC Investor Deck

**Best for:** Seed and Series A fundraising, startup demos, accelerator presentations, angel pitches.

**Core principle:** Lead with the unfair advantage — the unique insight, proprietary capability, or distribution moat that makes you different. The deck signals the founders' competence and execution ability; its visual quality is interpreted as a proxy for the company's quality.

**12-slide sequence:**
1. **Company Purpose** — one sentence: what you do and for whom (not a tagline; a clear value statement)
2. **Problem** — the specific pain, with scale/frequency/severity data; make it visceral
3. **Solution** — your product in its most compelling form; one killer screenshot or demo
4. **Why Now** — the tailwind: regulatory change, technology unlock, demographic shift, behavior change
5. **Market Size** — TAM → SAM → SOM; bottom-up sizing preferred over top-down
6. **Product** — how it works; key differentiating features; the demo moment
7. **Business Model** — how you make money; unit economics if available (CAC, LTV, payback period)
8. **Go-to-Market** — how you acquire the first 1,000 customers; not a channel list, a sequenced strategy
9. **Competition** — positioning map or differentiation matrix; your moat
10. **Team** — why you specifically will win; relevant domain expertise, prior exits, unique access
11. **Traction / Financials** — the metrics that prove the thesis; growth rate matters more than absolute numbers
12. **The Ask** — how much you're raising, what milestones it funds, next check-in point

**Don't follow rigidly** — if your story doesn't need a slide (e.g., if competition is genuinely nonexistent), cut it. Choose only the slides that serve the story.

---

## Structure 4: Executive BLUF (Bottom Line Up Front)

**Best for:** C-suite status updates, budget requests, risk reviews, board presentations — any time the audience is time-poor and the answer matters more than the journey.

**Core logic:** Executives read decisions, not analyses. Lead with the recommendation. Defend it with evidence if challenged.

**SCR Framework:**
- **Situation** — brief context; what everyone already knows (1 slide max; 2–3 bullets)
- **Complication** — what has changed, what problem exists, what the current approach fails to address
- **Resolution** — your recommended action and expected outcome

**Slide sequence:**
1. **Title + One-Line Bottom Line** — the recommendation lives in the subtitle of the first slide
2. **Situation** — shared context, confirmed quickly (this signals you understand their world)
3. **Complication** — the specific issue that forces a decision
4. **Resolution / Recommendation** — what to do, with rationale
5. **Supporting Evidence** — 2–3 data points; don't drown them in charts
6. **Risks & Mitigations** — anticipate objections and address them proactively (this builds credibility)
7. **Next Steps** — owner, deadline, decision required from this audience

**Critical rule:** Executives skim slide titles during the presentation and read bodies in the leave-behind. Every slide title must be self-sufficient — it must communicate the point even if the body is never read.

---

## Structure 5: Technical Architecture / Deep Dive

**Best for:** Engineering reviews, architecture design presentations, data science results, research presentations.

**Core logic:** Technical audiences value precision, intellectual honesty, and well-reasoned tradeoffs. The "story" is intellectual — trace the problem space, the decision process, the results, and the implications.

**Slide sequence:**
1. **The Problem** — clear statement of what was being solved; constraints and non-goals
2. **Prior Approaches** — what was tried before and why it fell short; shows intellectual rigor
3. **Approach / Methodology** — how you tackled it; key decision points
4. **Architecture / Design** — system diagram, data flow, key components; use inline SVG diagrams
5. **Implementation Details** — critical technical decisions and their rationale (not every detail)
6. **Results / Benchmarks** — performance, accuracy, scale, latency data; charts preferred over tables
7. **Tradeoffs** — what this solution sacrifices; what it optimizes for; intellectual honesty
8. **Known Limitations** — enumerate what this doesn't solve (credibility builder)
9. **Implications / Next Steps** — what this enables; open questions; what comes next

**Design note:** Use monospace fonts for code and commands. Inline SVG for system diagrams (not screenshot images). Syntax-color-inspired palettes match the audience's mental model.

---

## Structure 6: Educational / Conference Talk

**Best for:** Conference presentations, training sessions, workshops, explainer presentations for mixed-expertise audiences.

**Core logic:** Build the mental model (scaffolding) before adding detail. Teach the framework; then fill it in. Serve all three audience tiers: primary (experts), secondary (adjacent), tertiary (novices).

**Slide sequence:**
1. **The Hook** — a striking fact, counterintuitive claim, or vivid scenario that creates curiosity
2. **The Big Question** — the intellectual tension that the talk will resolve
3. **Why This Matters** — establish stakes; what the audience gains from understanding this
4. **The Framework / Mental Model** — the organizing concept, often represented visually (the "box" everything else goes into)
5. **Section 1 + Evidence** — first major point with supporting data
6. **Section 2 + Evidence** — second major point
7. **Section 3 + Evidence** — third major point
8. **Worked Example / Case Study** — the framework applied to a real situation (makes abstract concrete)
9. **Counterarguments** — the smartest objections, addressed honestly
10. **Summary** — three things to remember (reinforcement)
11. **Resources / Next Steps** — where to go deeper

**Attention note:** In sessions longer than 10 minutes, vary the visual stimulus every 30–60 seconds and build tension-release cycles into the structure to prevent attention decay.

---

## Structure 7: Product Launch / Announcement

**Best for:** Product reveals, feature announcements, launch events, internal product demos.

**Steve Jobs structure:**
1. **Category Frame** — establish the market / category this product plays in
2. **The Problem** — why existing solutions fail; make the audience feel the frustration
3. **The Reveal** — the product, stated dramatically (often a single word or image)
4. **Deep Dive: Feature 1** — the first major capability with demonstration
5. **Deep Dive: Feature 2** — the second capability
6. **Deep Dive: Feature 3** — the third capability ("One more thing" cadence)
7. **The "Aha" Moment** — the hero use case that makes it all click together
8. **Ecosystem / Integration** — how it fits the broader context
9. **Price / Availability** — clear, simple, direct
10. **Call to Action** — what to do now (order, download, share, preorder)

**Design note:** Product launches benefit from cinematic dark aesthetics, full-bleed imagery, extreme minimalism, and single large words at massive scale.

---

## Structure 8: Case Study

**Best for:** Consulting deliverables, client reference stories, proof-of-concept presentations, portfolio pieces, testimonial-based selling.

**Core logic:** Real stories are persuasive in ways that abstract claims are not. The audience sees themselves in the client's situation and imagines the same transformation happening for them.

**5-beat sequence:**
1. **Context** — who was the client? What was their situation and constraints? (Be specific — vagueness undermines credibility)
2. **Challenge** — what specific problem needed solving? Why was it hard? What was at stake?
3. **Approach** — how was it addressed? What made this approach different from alternatives?
4. **Results** — what happened? Quantify everything possible (% improvement, time saved, revenue generated, cost reduced)
5. **Lesson / Takeaway** — what does this mean for the audience in the room right now?

**Design note:** Use real client logos (with permission) or abstract industry labels. The Results slide is the hero slide — make the numbers unmissable with oversized typography.

---

## Structure 9: Customer Journey

**Best for:** Sales presentations, product demos, UX presentations, impact storytelling for marketing.

**Core logic:** Show the audience what life looks like at each stage of the customer's transformation — from pain to resolution. The audience projects themselves into the story.

**4-stage arc:**
1. **Before** — the pain, frustration, inefficiency, or unmet need before discovering your solution. Make it visceral and specific.
2. **Discovery** — the moment of finding your solution. What made them choose it? What was the "aha"?
3. **Experience** — what it's like to use the product or service. Show the interface, the workflow, the interaction — make it tangible.
4. **After** — the transformed state. What is life like now? What is possible that wasn't before? Quantify if possible.

**Tip:** Pair each stage with a real customer quote or micro-testimonial if available. Social proof amplifies every stage.

---

## Universal Slide Content Rules

These apply regardless of which structure is chosen:

### Action Titles — Non-Negotiable

Every content slide title is an **action sentence** with a verb that states the point of the slide. Reading only the titles should tell the complete story.

| ❌ Topic Title | ✅ Action Title |
|---|---|
| "Market Analysis" | "The APAC market grows 3× faster than North America through 2027" |
| "Team Background" | "Our founding team has built and exited two companies in this space" |
| "Q3 Results" | "Q3 revenue exceeded guidance for the third consecutive quarter" |
| "Competitive Landscape" | "We are the only solution that serves both SMB and enterprise without segmentation" |
| "Product Features" | "Three capabilities that no other vendor offers simultaneously" |

### Slide Count Guidance

| Presentation Length | Recommended Slides |
|---|---|
| 5-minute pitch | 8–10 |
| 15-minute presentation | 12–15 |
| 30-minute deep dive | 18–25 |
| 60-minute workshop | 30–40 |

Guy Kawasaki rule of thumb: **10 slides / 20 minutes / 30-point minimum font**. A useful starting constraint; adapt for context.

### The 80/20 Content Filter

80% of impact comes from 20% of content. Ask of every slide: *"If this were removed, would the core argument survive?"* If yes, move it to the appendix.

The appendix is not a dumping ground — it is a carefully organized reference library for follow-up questions. Label each appendix slide clearly.
