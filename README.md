# Citation coverage check pattern

A pattern note and a small runnable reference demo for checking that every claim in a draft answer carries at least one citation to a known source. The pattern connects to Txvni, an AI deal workspace built by Nirmeet Rao for private equity, hedge fund, and family office teams. Txvni ingests documents and spreadsheets for cited question answering, and this repository shows one small mechanism that supports that kind of product, which is a coverage check that flags any claim left without support.

## The problem

A cited answer can look trustworthy while some of its claims carry no source at all. A reader who sees citations on most lines may assume every line is supported, and the unsupported lines are often the ones that matter most. Checking coverage by hand is slow and easy to skip when a draft is long.

The fix is to check each claim at intake, confirm that any citation it names points at a known source, and list every accepted claim that carries no citation as uncovered. An uncovered claim is visible work for a reviewer, not a quiet gap inside a finished answer.

## What the pattern requires

1. Every claim carries an identifier, a text, and a list of citations, which may be empty.
2. Intake rejects a claim with no identifier as a missing identifier, a repeated identifier as a duplicate item, a claim with no text as a missing text, and a claim naming a source outside the known set as an unknown source.
3. The known source set is held in one place, so every check uses the same definition of a valid source.
4. An accepted claim with at least one citation is covered, and an accepted claim with no citation is uncovered and listed for review.
5. Only accepted claims are counted for coverage, and the uncovered list is printed alongside the results.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented claims into the check. Six claims are accepted, four are rejected for four named reasons, four accepted claims are covered, and two accepted claims are uncovered and listed for review. All of its built in checks pass.

The docs folder holds the pattern note: why coverage is checked claim by claim, why unknown sources are rejected at intake, and what the demo does and does not model.

## What this is not

This demo is not the Txvni product and it holds no real deal document. It works on invented claims and invented sources in memory only, reads no file from disk, and claims nothing about answer quality. A real product would add the steps this demo does not model, such as checking that a citation actually supports the claim it is attached to, ranking sources, and handling source updates. None of those are modeled here.

## Links

1. Txvni case study: https://github.com/zaczee77/txvni
2. Grounded answers with citations: https://github.com/zaczee77/grounded-answers-citations
3. Portfolio: https://nirmeetrao.com
4. GitHub: https://github.com/Zaczee77
5. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
