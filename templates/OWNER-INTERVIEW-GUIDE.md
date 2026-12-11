<!--
OWNER INTERVIEW GUIDE — carry as-is. How the agent + person pair get from the system's owners what the code can't tell them: intent, history, what's deliberate and what's accidental. Read, not filled in. Answers land in the docs they belong to as (confirmed: <name>, <date>), and the interview itself is recorded in that block's status report. See docs/00_WAYS_OF_WORKING.md §3 (Confirm) and §7.
-->

# Owner Interview Guide — asking what the code can't answer

| Field   | Value |
| ------- | ----- |
| Status  | Proposed |
| Owner   | DrewskiLabs |
| Reader  | Agents and people preparing or running an owner interview |
| Purpose | How to turn recon's open questions into confirmed intent, without asking owners what the code already says. |

The code shows **what** a system does and **how**. It almost never shows **why**, whether a behaviour is **intended**, or what is **on its way out**. Those answers come from people. The owner interview is how the kit gets them, and how *inferred* rationale becomes *confirmed* ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §4.2).

This guide is **carried as-is** and **read, not filled in**.

---

## 1. When to interview

- **After recon**, once for the whole system. Questions are specific because the code has been read; the answers reshape the documentation plan.
- **At Confirm, for each area.** The owner reviews the area's docs and answers its open questions.
- **When blocked mid-area.** If an area can't be documented honestly without an answer, stop and ask rather than guess. Record the block in the status report.

Never interview **before** recon: without the code read, the conversation drifts into the owner describing the system from memory. That produces exactly the README the kit is trying not to launder.

## 2. Who to ask

- **Maintainers** of the repo or component: intent, history, what's deliberate.
- **Whoever runs it**: deployment, monitoring, incidents, backups (feeds operations and deploy contracts).
- **A product or business owner**: purpose and users (feeds the product overview).

Record each person's role, not just their name, so a later reader knows what their confirmation covers.

## 3. How to run it

- **Send the questions ahead.** Owners answer better with time to check, and a written list keeps the interview short (30–60 minutes).
- **Ask about cited code, not in the abstract.** "This retry loop ([link]) gives up after three attempts. Is three deliberate?" beats "how does retrying work?"
- **Don't ask what the code already answers.** It wastes the owner's time and signals that recon wasn't done.
- **Don't lead.** Ask "is this intended?", not "this is a bug, right?". A leading question gets a polite yes.
- **One theme at a time** (§4). Reflect answers back in your own words before moving on.
- **The owner describes intent; the code describes behaviour.** When they disagree, record both. The gap is often the most valuable thing the interview finds: a defect, or a doc that has been wrong for years.

## 4. The question ladder

Pick the themes that apply; most interviews don't need all nine.

### 4.1 Purpose and users → *product overview*
- What is this system for, and who relies on it?
- What would break, and for whom, if it stopped tomorrow?

### 4.2 Boundaries and ownership → *system map*
- Is the scope from recon right? Any repo or component missing, or included by mistake?
- Who owns each component now? What's deprecated, frozen or being replaced?

### 4.3 The repo's own docs → *existing-docs strategy, documentation plan*
- Which of the repo's own docs do you keep current, and which are a historical record?
- Recon's proposed strategy for each (adopt / supersede / ignore): does it match how you'd want them treated?
- Ask this early when the repo has substantial docs: the answer decides, area by area, whether the docs repo links to them or writes fresh ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §4.8).

### 4.4 Intent behind specific choices → *recovered ADRs*
- The choices recon flagged as unusual, each with its citation: why was it done this way?
- Was an alternative tried and dropped?

### 4.5 Deliberate or accidental → *open questions, assessment*
- The surprising behaviours recon or a probe found, each cited: intended, tolerated or a bug?
- **An answer of "a bug" is not something the docs fix.** The doc records actual behaviour, the open question is closed with the owner's answer, and the bug is noted for the assessment.

### 4.6 History → *recovered ADRs*
- Big rewrites, migrations or reversals, and what drove them.
- Code that looks abandoned: dead, dormant or still needed?

### 4.7 Operations → *operations, deploy contract*
- How is it deployed and rolled back? How do you know it's healthy?
- What breaks most often? Has a restore from backup ever actually been done?

### 4.8 Known problems and sensitivities → *assessment, security*
- What worries you most about this system?
- Is there anything that shouldn't be documented widely: security weaknesses, customer names, commercial terms? This sets who sees assessments ([`00_WAYS_OF_WORKING.md`](../docs/00_WAYS_OF_WORKING.md) §8).

### 4.9 Readers → *reading paths*
- Who will read these docs, and what do they need to do with them?
- What do new people get wrong most often?

## 5. Recording answers

- **In the docs, at the claim:** `(confirmed: <name>, <YYYY-MM-DD>)` on the statement the answer supports.
- **In the status report:** who was interviewed, their role, the date, which questions were answered, and which remain open.
- **Raw notes stay out of the docs repo** if they contain anything sensitive: keep them in a gitignored path.
- **Attribute carefully.** Only attach a confirmed label to what the person actually said. Offer them the attributed statements to check. Never record opinions about colleagues.
- **Unanswered questions stay open** in the doc's *Open questions* section. An unanswered "why" stays `(inferred)`; it is not quietly upgraded because an interview happened.

## 6. When to stop

The interview has done its job when:

- [ ] Every question sent ahead is answered, deferred to a named person, or explicitly unknown.
- [ ] Contradictions between the owner's account and the code are recorded, both sides cited.
- [ ] Changes to scope, ownership or ordering are noted for the system map and documentation plan.
- [ ] Where the repo has docs of its own, the existing-docs strategy for each area is agreed.
- [ ] Anything the owner asked to keep restricted is noted, with who may see it.

## 7. Anti-patterns

- **Interviewing before recon**: the owner's memory becomes the source, and the docs inherit its gaps.
- **Asking what the code says**: wastes the owner's time and the session's credibility.
- **Treating the owner as the source of behaviour**: owners know intent; the code (or a probe) decides what actually happens.
- **Leading questions**: "that's a bug, right?" gets agreement, not information.
- **Over-attributing**: putting a confirmed label on something the agent inferred and the owner merely didn't contradict.
