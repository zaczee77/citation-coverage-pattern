# Demo: citation coverage check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every claim and source in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 coverage_demo.py

## What it does

1. It receives 10 invented claims, each with an identifier, a text, and a list of citations.
2. Intake rejects a duplicate item, a missing identifier, a missing text, and an unknown source, which leaves 6 accepted claims.
3. Each accepted claim is checked against a known set of three sources, which are doc a, doc b, and doc c.
4. Four accepted claims carry at least one citation and are covered, and two carry none and are listed as uncovered for review.
5. It prints the counts for the set, the full list of rejection reasons, the covered list, and the uncovered list.

## Expected result

Six claims are accepted. Four are covered and two are uncovered and listed for review. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Txvni product. It holds no real document, no real claim, and no claim about answer quality. It checks that a citation exists and names a known source, and it never checks whether that source actually supports the claim.
