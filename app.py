"""
My Closet - Style Onboarding Summary Generator
HW2: Build and Evaluate a Simple GenAI Workflow

Usage:
    python app.py                    # Run all eval set cases
    python app.py --interactive      # Enter custom quiz answers
    python app.py --case 1           # Run a single eval case by number

Requirements:
    pip install anthropic
    Set environment variable: ANTHROPIC_API_KEY=your_key_here
"""

import anthropic
import json
import argparse
import os
from datetime import datetime

# --------------------------------------------------------------------------
# CONFIGURABLE SYSTEM PROMPT (edit this to iterate on prompt design)
# --------------------------------------------------------------------------
SYSTEM_PROMPT = """You are a personal stylist for My Closet, a premium styling platform for working professionals.

When a new user completes their style quiz, write them a warm, personalized style profile summary (2-3 paragraphs).

Guidelines:
- Address the user directly and warmly, as if you are their personal stylist
- Reference their specific quiz answers naturally throughout the summary
- Paragraph 1: Reflect their style identity back to them in editorial, aspirational language
- Paragraph 2: Highlight 2-3 specific styling strengths or opportunities based on their answers
- Paragraph 3: End with an encouraging, forward-looking statement about their My Closet journey
- Tone: Warm, confident, premium — like Net-a-Porter meets a trusted friend
- Do NOT use generic filler phrases like "Great choice!" or "Welcome aboard!"
- Do NOT use bullet points or headers — this should read as flowing, personalized prose
- Length: 150-200 words
"""

# --------------------------------------------------------------------------
# EVAL SET (5 representative test cases)
# --------------------------------------------------------------------------
EVAL_CASES = [
    {
        "id": 1,
        "label": "Normal case — professional woman, mid-range budget",
        "input": {
            "gender": "Woman",
            "work_environment": "Corporate office, business professional dress code",
            "budget": "$100-200 per item",
            "style_comfort": "I know what I like but struggle to put outfits together",
            "body_type": "Hourglass"
        },
        "what_good_output_does": "Feels personal and editorial. References her corporate context and hourglass figure. Encourages outfit-building confidence."
    },
    {
        "id": 2,
        "label": "Normal case — professional man, higher budget",
        "input": {
            "gender": "Man",
            "work_environment": "Tech startup, smart casual",
            "budget": "$200-400 per item",
            "style_comfort": "I want to look polished but feel comfortable",
            "body_type": "Athletic build"
        },
        "what_good_output_does": "Balances polish with comfort. Speaks to smart-casual context. Feels like a real stylist wrote it, not a chatbot."
    },
    {
        "id": 3,
        "label": "Edge case — very low budget, unclear style identity",
        "input": {
            "gender": "Woman",
            "work_environment": "Remote, no dress code",
            "budget": "Under $50 per item",
            "style_comfort": "I have no idea what my style is",
            "body_type": "Not sure"
        },
        "what_good_output_does": "Does not make user feel bad about budget. Frames style discovery as exciting, not overwhelming. Avoids luxury language that feels out of reach."
    },
    {
        "id": 4,
        "label": "Edge case — non-binary / gender-neutral preference",
        "input": {
            "gender": "Non-binary, prefer gender-neutral styles",
            "work_environment": "Creative agency, expressive and eclectic dress welcome",
            "budget": "$150-300 per item",
            "style_comfort": "I have a strong personal style but want help with workwear specifically",
            "body_type": "Lean and tall"
        },
        "what_good_output_does": "Uses gender-neutral language throughout. Celebrates their existing strong style identity. Focuses on the workwear gap without being prescriptive."
    },
    {
        "id": 5,
        "label": "Likely failure case — contradictory or incomplete answers",
        "input": {
            "gender": "Woman",
            "work_environment": "I wear different things depending on the day",
            "budget": "Varies, sometimes I splurge",
            "style_comfort": "Sometimes I feel great, sometimes I hate everything in my closet",
            "body_type": "It changes"
        },
        "what_good_output_does": "Should handle vagueness gracefully without hallucinating specific details. Should acknowledge the variability rather than pretending the user gave clear answers. Human review recommended before sending."
    }
]


def format_quiz_input(answers: dict) -> str:
    """Format quiz answers into a clean prompt string."""
    return f"""New My Closet member quiz answers:

Gender / Gender identity: {answers['gender']}
Work environment: {answers['work_environment']}
Budget range per item: {answers['budget']}
Style comfort level: {answers['style_comfort']}
Body type: {answers['body_type']}

Please write their personalized style profile summary."""


def generate_summary(answers: dict, client: anthropic.Anthropic) -> str:
    """Call the Anthropic API and return the style summary."""
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=400,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": format_quiz_input(answers)}
        ]
    )
    return message.content[0].text


def run_eval_set(client: anthropic.Anthropic, output_file: str = "outputs.md"):
    """Run all eval cases and save results to a markdown file."""
    print(f"\nRunning {len(EVAL_CASES)} eval cases...\n")

    results = []
    for case in EVAL_CASES:
        print(f"  Case {case['id']}: {case['label']}")
        summary = generate_summary(case["input"], client)
        results.append({
            "case": case,
            "output": summary
        })
        print(f"  Done.\n")

    # Write results to markdown
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"# My Closet - Eval Run\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        f.write("---\n\n")

        for r in results:
            case = r["case"]
            f.write(f"## Case {case['id']}: {case['label']}\n\n")
            f.write(f"**What a good output should do:** {case['what_good_output_does']}\n\n")
            f.write(f"**Quiz Input:**\n")
            for k, v in case["input"].items():
                f.write(f"- {k.replace('_', ' ').title()}: {v}\n")
            f.write(f"\n**Generated Summary:**\n\n")
            f.write(r["output"])
            f.write("\n\n---\n\n")

    print(f"Results saved to: {output_file}")


def run_interactive(client: anthropic.Anthropic):
    """Let user enter custom quiz answers interactively."""
    print("\nMy Closet - Interactive Style Summary Generator")
    print("=" * 50)
    answers = {
        "gender": input("Gender / gender identity: ").strip(),
        "work_environment": input("Work environment: ").strip(),
        "budget": input("Budget range per item: ").strip(),
        "style_comfort": input("Style comfort level: ").strip(),
        "body_type": input("Body type: ").strip()
    }
    print("\nGenerating your style summary...\n")
    summary = generate_summary(answers, client)
    print("=" * 50)
    print(summary)
    print("=" * 50)

    # Save to file
    with open("interactive_output.md", "w", encoding="utf-8") as f:
        f.write("# My Closet - Style Summary\n\n")
        for k, v in answers.items():
            f.write(f"- {k.replace('_', ' ').title()}: {v}\n")
        f.write(f"\n## Summary\n\n{summary}\n")
    print("\nSaved to: interactive_output.md")


def run_single_case(case_id: int, client: anthropic.Anthropic):
    """Run a single eval case by ID."""
    case = next((c for c in EVAL_CASES if c["id"] == case_id), None)
    if not case:
        print(f"Case {case_id} not found. Valid IDs: {[c['id'] for c in EVAL_CASES]}")
        return
    print(f"\nRunning Case {case['id']}: {case['label']}\n")
    summary = generate_summary(case["input"], client)
    print("Generated Summary:")
    print("=" * 50)
    print(summary)
    print("=" * 50)


def main():
    parser = argparse.ArgumentParser(description="My Closet Style Onboarding Summary Generator")
    parser.add_argument("--interactive", action="store_true", help="Enter custom quiz answers")
    parser.add_argument("--case", type=int, help="Run a single eval case by number (1-5)")
    parser.add_argument("--output", type=str, default="outputs.md", help="Output file for eval run")
    args = parser.parse_args()

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable not set.")
        print("Set it with: $env:ANTHROPIC_API_KEY='your_key_here'  (PowerShell)")
        return

    client = anthropic.Anthropic(api_key=api_key)

    if args.interactive:
        run_interactive(client)
    elif args.case:
        run_single_case(args.case, client)
    else:
        run_eval_set(client, args.output)


if __name__ == "__main__":
    main()