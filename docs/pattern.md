# Pattern note: check coverage claim by claim

## Why coverage is checked claim by claim

An answer is a set of claims, and support attaches to claims one at a time. A check that only counts citations for the whole answer can pass a draft where one important claim has none, as long as other claims carry several. A claim by claim check makes the unit of support match the unit of reading, so the uncovered list names exactly the lines a reviewer must fix or remove.

Naming each rejection matters as well. A count of rejected claims alone does not tell a reviewer what to fix. A named reason points at the exact field that failed, so the draft can be corrected instead of guessed at.

## Why unknown sources are rejected at intake

A citation is only useful if it points at a source the system actually holds. A citation naming a source outside the known set may look like support while pointing at nothing that can be opened and read. Rejecting that claim at intake, with the reason unknown source, keeps false support out of the coverage count and sends the claim back before it can be quoted as fact.

## Why uncovered claims are listed, not dropped

An uncovered claim might be true, and it might even be supportable from a source the draft has not cited yet. Dropping it silently would lose information and hide the gap. Listing it for review keeps the claim visible, marks its support as missing, and lets a person decide whether to add a citation, rewrite the claim, or remove it. The check reports the gap, and the person owns the judgment.

## Why the known source set lives in one place

When the source set is scattered, two parts of a system can disagree about whether a citation is valid, and neither part is clearly wrong. Holding one known source set in one place gives the whole system a single definition of a valid source, and adding or removing a source becomes one deliberate edit that can be reviewed.

## What the demo models

1. A known set of three invented sources.
2. Intake checks for identifier, duplicate, text, and source validity.
3. A covered or uncovered label for each accepted claim.
4. A review list holding every accepted claim that carries no citation.

## What the demo does not model

1. Support quality. The demo never reads a source, so it cannot tell whether a citation actually supports its claim.
2. Ranking. The demo treats every known source as equal.
3. Updates. The demo never adds or removes a source while a check is running.
4. Quality claims. The demo prints counts for its sample only and claims nothing about real answers.

## Grounding

The pattern comes from Txvni, an AI deal workspace built by Nirmeet Rao that ingests documents and spreadsheets for cited question answering. No metrics, users, or outcomes are claimed for Txvni here. The claims, sources, and documents in the demo are invented for illustration.
