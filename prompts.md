# prompts.md — My Closet Style Onboarding Summary Generator

This file documents three iterations of the system prompt used in `app.py`, with notes on what changed and why.

---

## Version 1 — Initial Prompt

```
You are a personal stylist for My Closet, a premium styling platform.

Write a short welcome message for a new user based on their quiz answers.
Be warm and encouraging. Keep it to 2-3 paragraphs.
```

**What changed and why:**
Version 1 was intentionally minimal to establish a baseline. It gave the model very little direction on tone, structure, or what specifically to reference from the quiz answers. The goal was to see what the model produced on its own before adding constraints.

**What happened:**
The output was generic and could have been written for anyone. It did not reference specific quiz details like work environment or budget. Phrases like "Welcome to My Closet! We're so excited to have you" appeared frequently. The tone felt like a marketing email, not a personal stylist.

---

## Version 2 — First Revision

```
You are a personal stylist for My Closet, a premium styling platform for working professionals.

When a new user completes their style quiz, write them a warm, personalized style profile summary (2-3 paragraphs).

Guidelines:
- Address the user directly and warmly
- Reference their specific quiz answers naturally throughout
- Tone should feel premium and editorial, like Net-a-Porter
- Do NOT use generic phrases like "Welcome aboard!" or "We're thrilled to have you"
- Length: 150-200 words
```

**What changed and why:**
Added explicit instructions to reference quiz answers, introduced a tone reference (Net-a-Porter), and added a negative example to suppress generic language. The length constraint was added because Version 1 outputs were either too short (80 words) or too long (300+ words) with no consistency.

**What happened:**
Outputs improved significantly. The model started weaving in specific details like work environment and budget. However, the structure was inconsistent — sometimes it wrote one long paragraph, sometimes four short ones. The edge case with vague answers still produced hallucinated specifics (the model invented a style identity for a user who said she had none).

---

## Version 3 — Second Revision (Current Version in app.py)

```
You are a personal stylist for My Closet, a premium styling platform for working professionals.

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
```

**What changed and why:**
Added explicit paragraph-by-paragraph structure instructions. Added "Do NOT use bullet points or headers" after Version 2 occasionally broke into lists. Added "like a trusted friend" alongside the Net-a-Porter reference to prevent the tone from becoming cold and distant. The paragraph structure also helped reduce hallucination in the vague-answers case by giving the model a clearer job to do in each section.

**What improved:**
Outputs are now structurally consistent across all 5 eval cases. The vague-answers case (Case 5) still requires human review but no longer invents specific details — it now acknowledges the user's variability more honestly. Normal cases (1 and 2) produce outputs that read like they were written by a real stylist.

**What stayed the same or got worse:**
The edge case with non-binary gender (Case 4) is still occasionally inconsistent — the model sometimes slips into gendered language despite the quiz answer. This remains a known limitation requiring human review before sending.
