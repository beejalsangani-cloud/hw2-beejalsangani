# report.md — My Closet Style Onboarding Summary Generator

## Business Use Case

My Closet is a personal styling platform for working professionals aged 25-55. When a new user completes the onboarding style quiz, the platform needs to send them a personalized style profile summary — a warm, editorial paragraph that reflects their answers back to them and sets the tone for the styling relationship.

This task is currently done manually by human stylists at premium services like Stitch Fix, but it is expensive to scale. A well-prompted LLM can produce a first-draft summary that either gets sent automatically (for standard cases) or reviewed by a stylist before sending (for edge cases). Even a partial automation — handling 70-80% of cases without review — meaningfully reduces cost and improves response time for users.

---

## Model Choice

I used Claude claude-opus-4-5 via the Anthropic API. I chose it because the task requires nuanced tone matching — premium but approachable, personalized but not over-familiar — and Claude performs well on stylistic writing tasks. I did not test other models in this prototype, but a future iteration should benchmark against GPT-4o for cost and quality comparison, since this task would run at scale.

---

## Baseline vs. Final Design

**Baseline (Version 1 prompt):**
The initial prompt gave the model minimal direction: write a warm 2-3 paragraph welcome based on quiz answers. Outputs were generic, did not reference specific quiz answers, and read like automated marketing emails. Phrases like "We're so excited to have you on this journey!" appeared consistently.

**Final (Version 3 prompt):**
After two rounds of iteration, the prompt now specifies paragraph-by-paragraph structure, tone references (Net-a-Porter meets a trusted friend), explicit prohibitions against generic language and bullet points, and a word count target. The result is outputs that consistently reference the user's specific answers, maintain an editorial tone, and read as if written by a real stylist for that specific person.

The most meaningful improvement came from adding paragraph structure instructions in Version 3. Once the model had a clear job to do in each paragraph, it stopped padding with generic filler and stayed focused on the user's actual answers.

---

## Where the Prototype Still Fails

Two cases require consistent human review before deployment. Case 4 (non-binary user) occasionally produces gendered language despite the quiz answer specifying gender-neutral preferences — the model sometimes defaults to "she/her" mid-paragraph. This is a meaningful failure for a platform serving a diverse professional audience and would require either a post-processing filter or dedicated prompt handling for non-binary inputs.

Case 5 (vague and contradictory answers) is the harder problem. The model handles it more gracefully after Version 3 — it no longer invents a style identity — but the output is noticeably weaker than the normal cases. A real deployment should route vague-answer users to a human stylist rather than sending an AI-generated summary.

---

## Deployment Recommendation

I would recommend deploying this workflow in a limited capacity: auto-send for Cases 1 and 2 style inputs (clear gender, defined work context, articulated budget), with human review required for edge cases (non-binary gender inputs, vague or contradictory answers, very low budget combined with no style clarity).

A simple routing rule — flag any case where two or more fields contain vague or uncertain language — would catch most of the failure cases before they reach users. With that filter in place, estimated auto-send rate would be approximately 65-75% of new signups, which is a meaningful operational improvement over fully manual styling.

The prototype should not be deployed without a review queue and a way for users to request a human stylist if the summary feels off. The cost of a bad first impression on a premium platform is higher than the cost of the review time.
