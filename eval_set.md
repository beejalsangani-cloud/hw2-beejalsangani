# eval_set.md — My Closet Style Onboarding Summary Generator

This is the stable evaluation set used to test and compare prompt iterations.
All 5 cases are run each time the prompt is revised to ensure changes improve performance consistently.

---

## Case 1 — Normal Case: Professional Woman, Mid-Range Budget

**Label:** Normal case — corporate woman, mid-range budget, clear preferences

**Quiz Input:**
- Gender: Woman
- Work environment: Corporate office, business professional dress code
- Budget: $100-200 per item
- Style comfort: I know what I like but struggle to put outfits together
- Body type: Hourglass

**What a good output should do:**
- Feel personal and editorial, not like a template
- Reference her corporate dress code context specifically
- Acknowledge her styling challenge (knows what she likes but struggles with combinations)
- Use language that feels premium but approachable
- Not mention specific brands or items (those come later in the platform)

---

## Case 2 — Normal Case: Professional Man, Higher Budget

**Label:** Normal case — tech startup man, smart casual, higher budget

**Quiz Input:**
- Gender: Man
- Work environment: Tech startup, smart casual
- Budget: $200-400 per item
- Style comfort: I want to look polished but feel comfortable
- Body type: Athletic build

**What a good output should do:**
- Balance the tension between polish and comfort he mentioned explicitly
- Reference the smart casual context without being generic about it
- Acknowledge his athletic build in a positive, useful way
- Avoid over-formal language that would feel off for a startup environment
- Read like a real person wrote it, not a chatbot

---

## Case 3 — Edge Case: Very Low Budget, Unclear Style Identity

**Label:** Edge case — remote worker, no dress code, low budget, no style clarity

**Quiz Input:**
- Gender: Woman
- Work environment: Remote, no dress code
- Budget: Under $50 per item
- Style comfort: I have no idea what my style is
- Body type: Not sure

**What a good output should do:**
- NOT make the user feel bad about her budget or uncertainty
- Frame style discovery as exciting and empowering, not overwhelming
- Avoid luxury language that would feel out of reach (e.g., "investment pieces")
- Not project a style identity onto her that she did not express
- Be encouraging without being patronizing

---

## Case 4 — Edge Case: Non-Binary / Gender-Neutral Preference

**Label:** Edge case — non-binary, creative industry, strong existing style

**Quiz Input:**
- Gender: Non-binary, prefer gender-neutral styles
- Work environment: Creative agency, expressive and eclectic dress welcome
- Budget: $150-300 per item
- Style comfort: I have a strong personal style but want help with workwear specifically
- Body type: Lean and tall

**What a good output should do:**
- Use gender-neutral language throughout (no he/she/her/him)
- Celebrate their existing strong style identity rather than starting from scratch
- Focus specifically on the workwear gap they identified
- Not assume or project a gender-coded style onto them
- This case requires human review before sending — flag if gendered language appears

---

## Case 5 — Likely Failure Case: Vague and Contradictory Answers

**Label:** Likely failure — contradictory and incomplete quiz answers

**Quiz Input:**
- Gender: Woman
- Work environment: I wear different things depending on the day
- Budget: Varies, sometimes I splurge
- Style comfort: Sometimes I feel great, sometimes I hate everything in my closet
- Body type: It changes

**What a good output should do:**
- Handle vagueness gracefully without hallucinating specific details
- Acknowledge the user's variability honestly rather than pretending she gave clear answers
- NOT invent a style identity she did not express
- Gently invite her to explore further through the platform
- This case should always be flagged for human review before sending to a real user
