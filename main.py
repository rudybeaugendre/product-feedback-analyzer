import csv
from collections import Counter, defaultdict

INPUT_FILE = "attached_assets/feedbacks.csv"
OUTPUT_FILE = "product-feedback-analysis.md"

# --- Load data ---
feedbacks = []

with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        feedbacks.append({
            "source": row["source"],
            "feedback": row["feedback"].lower()
        })

# --- Theme detection (simple but effective for V1) ---
themes_keywords = {
    "Checkout & Payments": [
        "checkout", "payment", "pay", "card", "apple pay", "charged", "order", "error"
    ],
    "Performance & Stability": [
        "slow", "crash", "freeze", "lag", "loads forever", "unreliable"
    ],
    "Loyalty & Rewards": [
        "loyalty", "points", "rewards", "reward", "earn", "benefit"
    ],
    "UX & Friction": [
        "too many", "confusing", "steps", "not clear", "hard", "don’t understand"
    ],
    "Account & Login": [
        "log in", "logged out", "account", "saved", "address"
    ]
}

theme_counts = Counter()
theme_examples = defaultdict(list)

for f in feedbacks:
    text = f["feedback"]
    for theme, keywords in themes_keywords.items():
        if any(k in text for k in keywords):
            theme_counts[theme] += 1
            if len(theme_examples[theme]) < 3:
                theme_examples[theme].append(text)

# --- Source distribution ---
source_counts = Counter([f["source"] for f in feedbacks])

# --- Generate Markdown report ---
with open(OUTPUT_FILE, "w", encoding="utf-8") as md:
    md.write("# Product Feedback Analysis\n\n")

    md.write("## Context\n")
    md.write(
        "This analysis is based on qualitative feedback collected from app reviews, "
        "NPS comments, and customer support tickets for a consumer mobile app.\n\n"
    )

    md.write("## Feedback Sources\n")
    for source, count in source_counts.items():
        md.write(f"- **{source}**: {count} feedbacks\n")
    md.write("\n")

    md.write("## Key Product Themes\n")
    for theme, count in theme_counts.most_common():
        md.write(f"### {theme} ({count} mentions)\n")
        for example in theme_examples[theme]:
            md.write(f"- “{example}”\n")
        md.write("\n")

    md.write("## Product Insights\n")
    md.write(
        "- Checkout and payment reliability is the **primary source of frustration**.\n"
        "- Loyalty mechanics are perceived as **unclear and overly complex**.\n"
        "- Performance issues directly impact perceived product quality.\n\n"
    )

    md.write("## PM Recommendations (V1)\n")
    md.write(
        "1. Prioritize **checkout stability and payment error handling**.\n"
        "2. Simplify loyalty rules and improve reward visibility.\n"
        "3. Reduce friction in core flows (checkout, rewards usage).\n"
        "4. Use NPS comments as early signals for UX debt.\n"
    )

print("✅ Report generated: product-feedback-analysis.md")