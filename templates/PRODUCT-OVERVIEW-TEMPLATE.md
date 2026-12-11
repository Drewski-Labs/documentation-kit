---
id:     DOC-PRODUCT-OVERVIEW  # REQUIRED · stable + typed, see 00_WAYS_OF_WORKING.md §4.4
type:   product-overview
status: Draft  # Draft → Verified → Confirmed
---
<!--
PRODUCT OVERVIEW TEMPLATE — copy to docs/04_PRODUCT_OVERVIEW.md. What the system is for and who uses it, in plain language, for stakeholders. Most of it is about intent, which the code can't show: expect it to be largely (inferred) until a product or business owner confirms it. It reaches Confirmed only after that owner has reviewed it. No technical detail beyond what a stakeholder needs; link to the capability docs for the rest.
-->

# Product Overview — <System>

| Field        | Value |
| ------------ | ----- |
| Status       | Draft · Verified · Confirmed |
| Owner        | <name> |
| Reader       | Stakeholders; anyone new who needs the "what and why" first |
| Confirmed by | <product / business owner, date, or "not yet"> |
| Covers       | <the whole system> · Doesn't cover: <…> |
| Last updated | <YYYY-MM-DD> |

## 1. What it is

Two or three sentences a non-engineer can follow: what the system does and for whom.

## 2. Who uses it

| User or group | What they use it for | How they reach it | Basis |
| ------------- | -------------------- | ----------------- | ----- |
| … | … | <web app · API · internal tool · …> | (inferred) · (confirmed: <name>, <YYYY-MM-DD>) |

## 3. What it does

The main capabilities in plain language, each linking its capability doc in `capabilities/`.

- **<Capability>:** one sentence. <link>

## 4. What it doesn't do

Things people might expect that the system doesn't do, as observed ("there is no self-service sign-up; accounts are created by an admin ([link])"). Deliberate non-goals only with an owner's confirmation.

## 5. How it's used today

Usage, volumes, importance to the business, as the owner describes them. Delete if unknown, and say so in the status report.

## 6. Where it's heading

Only what an owner has confirmed: planned changes, replacements, retirement. Delete if none, rather than guessing.

## 7. Open questions

| Question | For | Status |
| -------- | --- | ------ |
| … | <product owner> | open |
