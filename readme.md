# 🧠 Product Feedback Analyzer

## Context
Product teams receive large volumes of unstructured feedback (app reviews, NPS comments, support tickets).
This project demonstrates how qualitative data can be transformed into clear product insights with minimal tooling.

## What this tool does
- Ingests raw CSV feedback data
- Normalizes and processes text feedback
- Identifies recurring product themes
- Generates a structured markdown report with:
  - Key pain points
  - Frequency by theme
  - Product-level insights
  - PM-ready recommendations

## Example output
- Checkout & Payments: 41 mentions
- Loyalty & Rewards: 41 mentions
- UX & Friction: 18 mentions
- Performance & Stability: 9 mentions

## Why it matters
- Helps Product Managers move faster from signal to decision
- Reduces reliance on manual tagging or spreadsheets
- Makes qualitative insights easier to share with stakeholders

## Tech stack
- Python
- CSV processing
- Markdown report generation

## Possible extensions
- Impact × frequency prioritization
- Time-based trend detection
- Executive summary generation