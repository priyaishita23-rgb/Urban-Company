# Interview Guide

> For Ishita. One 1-on-1 call per person, **25–35 minutes**, phone or video. Aim for 5–6 people.
> Goal: find out **what actually happened after their Urban Company booking**, and why they did or didn't book again, *even when nothing went wrong*.

---

## 1. The method in one paragraph

We use a **"tell me the story" (timeline) interview**. You don't ask people what they *would* do or what features they *want*; people are bad at predicting that. You ask them to **walk you through what really happened**: the booking, the day of service, and every time their home needed something since. The real reasons come out in the details ("oh, I just WhatsApp'd the AC guy from last time"). Your job is to keep them in **specific past moments** and keep asking **"what happened next?"** and **"why that?"**.

---

## 2. Who to interview

| Must have | Why |
|---|---|
| Completed a UC booking in the **last 6 months** | Brief rule |
| **At least 2 people who booked again within 90 days** | To see what makes people return |
| **At least 2 people who did NOT book again within 90 days**, and whose booking was **3+ months ago** (roughly June to early Sept 2026) | Otherwise we can't know they didn't return |
| **2+ service categories** across the group (e.g. cleaning + AC/repair + salon) | Brief rule |
| Fit the **target segment** we pick tonight | Brief rule |

Record each person's **total number of UC bookings** (the brief asks for it).

---

## 3. Before the call (2 minutes)
- Note from the screener form: which service, how long ago, returned or not, total bookings. **Don't read this back to them.** Let them tell the story.
- Have the notes template open (`research/_template.md`).
- If you want to record: ask permission first, record audio only, and **delete it after writing your notes**.

## 4. Rules while interviewing
1. **Ask about the last real time**, not "usually". ("Tell me about the *last time*…")
2. **Don't lead.** Never say "Did you leave because it was expensive?" Say "What happened then?"
3. **Ask "why" 2–3 times**, gently. ("Why him and not UC?" → "What made him easy?")
4. **Silence is fine.** Count to 3 before your next question; people fill the gap with the good stuff.
5. **Don't pitch or defend UC**, and don't mention discounts or our ideas.
6. **Write their exact words** for anything important (in quotes).
7. **Don't collect** booking screenshots, invoices, addresses, phone numbers or the professional's name. If they offer a screenshot, say "no need, just tell me."

---

## 5. The questions

### A. Intro and consent (2 min), read this out
> "Thanks for your time! I'm a student doing a research project on how people handle home services like cleaning, AC service or repairs. This is not for Urban Company and there are no right or wrong answers. I'm just interested in your real experience. It'll take about 30 minutes. Is it OK if I take notes? I won't use your name anywhere, and please don't share any screenshots, addresses or phone numbers."

### B. Warm-up (2 min)
1. Who lives in your home with you?
2. Which city are you in? Do you rent or own?
3. Who usually handles things like repairs, cleaning or maintenance at home?

### C. The booking story (7 min)
4. "Tell me about your Urban Company booking from [month]. What was it for?"
5. "What was going on that made you decide you needed it *then*?" *(trigger: broke down, festival, guests, season, moving…)*
6. "How did you decide to use Urban Company for it? Did you consider anyone or anything else?"
7. "How did you first come across Urban Company?" *(friend, ad, society, search…)* and "When was that?"

### D. The service day and right after (5 min)
8. "Walk me through the day of the service. How did it go?"
9. "After the professional left, what did you expect to happen next, if anything?"
10. "Did anything happen after: a message, a follow-up, a problem coming back?"
11. "Did you keep any way to reach that professional again? Did they offer one?" *(only if natural, never ask for the number)*

### E. Everything since (10 min): the most important part
12. "Since then, what else has your home or household needed? Repairs, cleaning, AC, pest control, salon, anything." *(Read out categories if they're stuck. Note each one.)*
13. For **each** need:
    - "When was that? What happened?"
    - "Who or what did you turn to?" *(UC, local person, the same professional directly, neighbour, building guard, WhatsApp group, family, did it yourself, ignored it)*
    - "Why them and not Urban Company?" → ask why once more
    - "How did you find them?" and "How did it go?"
14. "Is there anything your home needs right now that you've been putting off? Why?"

### F. The return decision (5 min)
**If they booked UC again:**
15. "What was the second booking for? What made you open Urban Company that time?"
16. "Did you think of anyone else first?"

**If they did NOT book again:**
15. "Was there any moment you thought of Urban Company but didn't book? What stopped you?"
16. "Did you know Urban Company also does [a service they needed since]?" *(ask only near the end, it's a little leading)*

**Everyone:**
17. "Looking back, what would have made booking Urban Company again the obvious thing to do?" *(Listen for the problem, not the feature.)*

### G. How they think about home services (3 min)
18. "Do you plan things like AC service or deep cleaning ahead, or wait until something goes wrong, or avoid it?" → "Why?"
19. "How do you know when something like your AC or water purifier is due for service?"

### H. Close (1 min)
20. "Roughly how many times have you booked Urban Company **in total**?" *(note the number)*
21. "Anything else about this you think I should know?"
22. "We're building a small tool from this research. Could you try it for 20 minutes on **Saturday morning**?"

> Running late? Keep **C, E, F and Q20**. Section E is the heart of the interview.

---

## 6. After each interview (3–5 min, right after the call)
1. **Tell Claude in chat** what the person said, typed or voice-dictated, messy and in any order. Start with the code (P1, P2…). **No names, phone numbers or addresses.** Try to include: city, household, total UC bookings, what they booked and when, whether they booked again within 90 days, everything they've needed since and who they turned to, and any exact quotes you remember.
2. Claude writes the structured notes into `research/P#.md` (private, never uploaded), asks about anything missing, and flags what to probe in the next interview.

## 7. What happens after all interviews (Friday evening)
1. **Claude synthesises** all notes: groups the quotes into themes, and builds the **"engine said X → interviews said Y"** table (validated / challenged / new).
2. **1-hour session together**: lock the problem statement (segment, moment, root cause, workarounds, user value, business value).
3. **MVP design**: one page for you to approve, then Claude builds it that night.
4. **Saturday morning**: 3 of these people test the MVP.
