"""Emit the one-shot TypeScript prompt formula as /output/entry.txt."""

import os

ENTRY = (
    "ROLE: You are a senior TypeScript engineer. "
    "Build the app in one pass, zero bugs. "
    "CONSTRAINTS: strict mode on; no any, no unknown casts, "
    "no @ts-ignore; every function fully typed; "
    "every error handled, no silent catch; no unused code. "
    "BUILD: 1) Plan file layout. 2) Implement. "
    "3) npm run build — fix every error. "
    "4) npm test — a test for each public function and edge case. "
    "5) npm run lint — zero warnings. "
    "VERIFY: rerun build + tests + lint from clean, "
    "paste the passing output, list what you checked. "
    "SHIP only when all three pass. "
    "PROJECT: <name>. STACK: <stack>. FEATURES: <list>."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
