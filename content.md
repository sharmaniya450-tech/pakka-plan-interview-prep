# Pakka Plan: interview prep Q&A

## How to use this doc

These are 68 questions a design-lead interviewer is likely to ask about the Pakka Plan take-home, in the order the work happened, each with a model answer in your own voice. Read the answers aloud once, then put them in your own words: the numbers and the reasons matter more than the exact phrasing.

- **Answer shape:** lead with the decision, give the evidence (a survey number or a constraint from the brief), then name what you rejected and why.
- **Numbers to know by heart:** 20 survey responses; 80% one person books for everyone; 70% delay is deciding vs 20% paying; 65% say reminding is the worst part; 70% want seats together; scores 87 / 75 / 54; ₹455 all-in; 30-minute hold; 3–6 seats; under 60% sold and more than 3 hours away.
- **Be honest about limits:** n = 20 is directional, and six assumptions (A1–A6) are untested. Interviewers trust a designer who names their own gaps.

## 1. Opening and the brief

**Q1. Walk me through the assignment in two minutes.**

The brief was a complaint from Rohan, 21: every time his group plans a movie, one person pays ₹2,500–3,000 upfront so they don't lose seats, then spends days chasing friends for money. If they wait for everyone first, the good seats go. I researched it with a 20-person survey, found that the delay comes from friends *deciding* (70%), not paying (20%), and designed Pakka Plan. Friends say "I'm in" for free, the organiser pays only their own seat to hold the rest for 30 minutes, and each friend pays their own seat by a web link. I explored three serious directions, scored them, and built a design system, a clickable prototype, a flows-and-states map and an 18-slide case study.

**Q2. What did the brief actually ask for, and what were the constraints?**

Think like a BookMyShow employee: protect revenue, theatre inventory and against fraud. The brief warned that "free unlimited seat holds could hurt revenue or invite inventory abuse". It had to be realistic and shippable, with no wallet, chat or social network inside BookMyShow, and it asked me to go deep on one flow rather than wide on many. It also said keep BookMyShow's visual DNA, but substance over polish.

**Q3. How did you read the complaint? What's the real problem underneath it?**

Rohan names three pains: fronting the money, chasing people, and losing seats if he waits. I treated those as hypotheses, not facts. The survey showed the money itself is minor (only 20% struggle to arrange it). The real pain is his *role*: he becomes planner, payer and debt collector at once. And the delay happens while friends decide, not while they pay. So the problem isn't "split the bill", it's "lock seats early without making one person the banker".

**Q4. How did you plan 48 hours?**

Roughly: first quarter on research and synthesis (survey, journey, needs), second on ideation and lo-fi directions with scoring, third on the design system and hi-fi prototype, last on edge cases, flows, and the case-study deck. I deliberately went deep on one flow (organiser + friend) and covered the rest as states and edge cases instead of more screens.

**Q5. Who is the user? Why design for the organiser first?**

There are two users: the organiser and the invited friends. 80% of groups have one person who books for everyone, so the organiser is the bottleneck and carries the pain. But a solution only works if friends act, so the friend flow had to be near-zero effort: a WhatsApp link, no app, OTP + UPI.

**Q6. How did you think as a BookMyShow employee, not just a user advocate?**

Every decision had a business test: does this create a real ticket sale, does it tie up inventory without money, and can it be abused? That's why a hold only starts after the organiser pays a real ticket, why it's limited to shows under 60% sold and more than 3 hours away, and why theatres set a per-show cap on unpaid held seats.

## 2. Research

**Q7. What was your research method?**

Five steps, each with an artefact: I broke the complaint into its claims; looked at 4+ analogous situations (cinema group booking, gaming lobby "ready" checks, IRCTC Tatkal, railway RAC, airline holds); reviewed 10+ secondary references, including BookMyShow's own app, which I captured from my phone; ran a 20-person survey; and ran 5 usability tests on a lo-fi Figma flow.

**Q8. Why a survey and not interviews, given you had 48 hours?**

I needed to know *how common* each part of the complaint was before choosing what to solve, and a survey gets that fastest. Interviews explain *why*, so I used the survey to recruit for them: 80% of respondents agreed to a follow-up conversation. The survey sized the problem; the interviews and usability tests are where the why comes from.

**Q9. How did you design the survey questions?**

As a funnel: context (how often they go in groups) → current behaviour (who books, how payment works) → how often it goes wrong (delays, lost seats, giving up) → causes from the organiser's side → causes from the invitee's side → priorities → one open story → consent for follow-up. I asked about past behaviour ("what usually happens", "have you ever") rather than opinions about a future product, because people predict their own behaviour badly.

**Q10. Why did you ask the organiser and invitee questions separately?**

Because they want opposite things. The organiser wants commitment early; the invitee wants to wait. Q4 and Q7 asked about organiser pain, Q8 asked "what makes *you* delay confirming". That gave both halves of the empathy map and exposed the core tension the design had to resolve.

**Q11. How did you avoid leading questions or bias?**

Multi-select for causes, because real delays rarely have one reason. Escape options like "I haven't experienced this" and "Not sure" so people don't invent answers. Neutral wording that doesn't mention a solution. And I didn't ask "would you use a group booking feature", because everyone says yes to that.

**Q12. What did the survey tell you? Give me the three most important numbers.**

80% say one person books for everyone. 70% say the delay is people deciding whether to come, versus 20% who delay paying. 65% of those who paid upfront say reminding people is the worst part, versus 20% who struggle to arrange the money. Together: the pain is the organiser's role, and the delay is in deciding.

**Q13. Did anything surprise you?**

That money wasn't the problem. I expected "fronting ₹3,000" to dominate, but arranging the money was only 20%. That changed the solution from "split the bill" to "lock seats early and hand off the chasing". It's also why Smart Split, which only fixes collection, lost.

**Q14. n = 20 is small. Why should I trust it?**

You shouldn't treat it as proof, and I don't. It's directional: it told me where to look and which hypotheses to drop. The gaps were large (70% vs 20%), so the direction is unlikely to flip with more data. The real validation is the next step: interviews with the people who opted in, usability tests on the hi-fi prototype, and an A/B pilot.

**Q15. What did the 5 usability tests change?**

They were on a lo-fi Figma flow and checked comprehension, mainly whether people understood when seats are actually held. The hi-fi screens were then held to three questions every screen must answer: "Are my seats locked right now?", "Exactly how much will I pay?" and "What happens when the timer hits zero?". (Add one or two specific things a tester got wrong; concrete examples land far better than a summary.)

## 3. Synthesis

**Q16. Walk me through the user journey you mapped.**

Five stages for the organiser: Suggest → Wait → Book → Chase → Watch. Mood dips at Wait (seats might go), Book (he fronts everyone's money) and Chase (days of reminders). The dips told me where to intervene: shorten the Wait without forcing Book early, and remove Chase entirely.

**Q17. What's in the empathy map, and what are the inference points?**

Thinks: "if we wait, the good seats go". Behaviour: books for everyone, collects later, sends reminders. The two inference points: the pain is his role, not the money; and the delay is in deciding, not paying. Those two lines drove every later decision.

**Q18. What were your hypotheses, and which did the survey break?**

I wrote seven (H1–H7) before seeing the data, things like "one person usually books for everyone" and "delay comes from deciding, not paying". Six were validated. H7, "friends want to commit before paying", was only partly supported: 35% won't pay until the plan is final, and 50% are unsure they can make it. That's why "I'm in" is free but doesn't hold a seat, rather than a stronger soft commitment.

**Q19. What's the difference between your hypotheses and your assumptions?**

Hypotheses were about user behaviour and the survey could test them. Assumptions (A1–A6) are things the survey can't answer: can groups pay within ~30 minutes, will friends pay through a browser link with OTP, will theatres accept 30-minute holds, can BookMyShow confirm seats one by one inside a hold, will friends accept seats assigned in payment order, and does it add bookings rather than just moving them. I listed each with how to test it.

**Q20. What were the needs, and how did you rank them?**

Six needs, ranked by survey evidence. High: N1 lock good seats together early (70% rank it first), N5 commit before paying (70% delay is deciding), N2 hand off paying and reminding (65%). Medium: N3 see who's in and who has paid (35%). Low: N4 not front the whole amount (20%). Assumed: N6 pay without installing the app. Ranking by evidence stopped me over-designing for the money problem.

**Q21. What was your problem statement?**

The organiser must choose between losing good seats and becoming the group's banker, because friends commit at different times and only one person can book and pay. The How Might We: let the organiser lock seats early while each friend commits and pays on their own timeline, without holding unpaid seats so long that theatres lose out.

## 4. Ideation and decisions

**Q22. How did you generate ideas?**

A narrowing funnel: 30 analogies → 20 raw ideas → 5 directions → 3 philosophies → 1 concept. Four analogies shaped the final design: cinema group booking, the gaming lobby "ready" check (staged commitment), IRCTC Tatkal (a fixed quota) and railway RAC (being honest about partial certainty). Airline holds inspired the time-boxed hold.

**Q23. What concepts did you explore before converging?**

Six lo-fi concepts first, then I cut to the three that represent different philosophies:

| Concept | Philosophy | Verdict | Why |
| --- | --- | --- | --- |
| Pakka Plan | Share the commitment | Chosen (87) | Hits the high-priority needs; every payment is a normal ticket sale |
| Smart Split | Fix the collection | Rejected (75) | Only fixes chasing; Rohan still fronts ₹2,500–3,000; BookMyShow would move money between users |
| Group Tatkal | Sell the scarcity | Rejected (54) | Charges users more and doesn't touch the real delay, which is deciding |
| Hold & Split | Paid hold fee | Rejected, mechanics merged in | No evidence anyone pays a ₹20/seat fee; it charges the wrong person |
| Group Commit (UPI block) | Reserve money, charge later | Parked for phase 2 | Depends on bank support; users confuse "blocked" with "paid" |
| Anyone can start it | First payer starts the hold | Rejected | Organiser loses control; harder to explain; more fraud surface |
| Pay Together | Refund the organiser as friends pay | Rejected | One booking = one ticket QR, so splitting it is a backend rewrite; refunds take days |

**Q24. Why did Smart Split lose? It's simpler.**

It's the obvious answer, and it scored second. But it only solves collection. Rohan still pays ₹2,500–3,000 upfront, which is the heart of his complaint, and it doesn't touch the bigger problem: the delay while friends decide. It also needs BookMyShow to move money between users, which adds regulatory complexity.

**Q25. Why no hold fee? It would stop abuse.**

There was no evidence anyone would pay it, and it lands on the wrong person: for six seats, the organiser pays ₹120 before buying a single ticket. The organiser's own paid ticket does the same job better: abusing a hold costs a real ticket, and that ticket is revenue, not a fee.

**Q26. Why not use UPI one-time block, like IPO applications? It guarantees the money.**

It's the strongest money guarantee, so I parked it rather than dropped it. But it depends on bank and payment-provider support for this use case, users confuse "blocked" with "paid", and seats aren't protected while you wait for everyone to block. Good phase-2 candidate.

**Q27. How did you score the concepts? Isn't a weighted score just your opinion in numbers?**

Partly, and I say so. But the weights came from the research, not my taste: criteria like locking seats early, commit-before-pay, handing off chasing, effort for friends, inventory risk, fraud surface, feasibility and clarity, weighted by how strongly the survey backed each need. The value is that it forces trade-offs into the open. Pakka Plan scored 87, Smart Split 75, Group Tatkal 54.

**Q28. What did you keep, drop and park?**

Kept: a shared hold, a free "I'm in", the organiser's ticket starting the hold, pay-your-own by link, seats filling outward, a per-show cap. Dropped: the ₹20 hold fee, a wallet balance, refunding the organiser, a Tatkal surcharge. Parked: UPI block.

**Q29. What constraint from outside design shaped the solution most?**

UPI rules. Person-to-person UPI collect requests ended on 1 October 2025, so friends can't request money from each other through UPI. BookMyShow, as a merchant, still can. That made "each friend pays BookMyShow directly for their own ticket" both the cleanest and the most compliant option.

## 5. The solution and UI decisions

**Q30. Explain Pakka Plan in one breath.**

Rohan picks 3–6 seats in one row and shares the plan on WhatsApp; friends tap "I'm in" for free; when he's ready he pays ₹455 for his own seat, which holds the rest for 30 minutes; each friend pays their own seat by a web link with OTP and UPI and gets their own ticket; seats fill outward from Rohan, and unpaid seats at the end are released at the deadline with no charge.

**Q31. Why does "I'm in" hold nothing?**

Because a free hold is exactly what the brief warned against: it ties up inventory with no money. "I'm in" solves the real delay, deciding, by giving friends a zero-cost way to commit. The seat is only held once real money (the organiser's ticket) is on the table.

**Q32. Why is the organiser's ticket the trigger for the hold?**

It makes holding accountable. A hold costs a real, non-free ticket, so nobody holds seats casually or abusively, and BookMyShow already has a sale before any seat is tied up. It also matches behaviour: the organiser is already the one most committed.

**Q33. Why do seats fill outward from the organiser?**

So the group always sits together. Seats are assigned in payment order, next to the organiser, which means unpaid seats are always at the far end of the row. Releasing them never leaves a gap in the middle of the group. The trade-off: friends can't pick their exact seat, which is assumption A5 to test.

**Q34. Why 30 minutes? Why 3–6 seats? Why one row?**

30 minutes is long enough for a group that has already said "I'm in" to pay on UPI, and short enough for theatres to accept; it's assumption A1/A3, with 10 minutes as a fallback if theatres push back. 3–6 covers typical friend groups while limiting how much inventory one plan ties up. One row keeps the "sit together" promise simple and makes outward filling possible.

**Q35. Why a mobile-web link for friends instead of the app?**

The invite arrives on WhatsApp, and requiring an app install would kill conversion for the friend who's only half-interested. A browser page with phone OTP and UPI is the least effort that still verifies a real person. This is need N6, which is still an assumption (A2).

**Q36. How did you make the money clear?**

Every payment screen shows one all-in number, ₹455, with the split in brackets (₹400 ticket + ₹55 fees), so nobody sees a surprise at checkout. Copy rules: plain words like held, released, refunded and "not charged" for anything about money or seats; the fun "Pakka Plan" name only on headers and celebrations.

**Q37. Why a clock time instead of a countdown timer?**

A ticking timer creates anxiety and reads like fake urgency. "Held until 6:40 PM" is calm and easier to plan around. A live countdown appears only in the last 5 minutes, when it's actually useful.

**Q38. Which UX principles guided the design?**

Jakob's law: reuse BookMyShow's seat map, seat colours and ticket card, WhatsApp sharing and a standard UPI flow. Hick's law: one primary action per screen, UPI preselected. Commitment and consistency: a free "I'm in" before the bigger step of paying. Tesler's law: the system absorbs the complexity (holds, release, refunds). Postel's law: a grace period instead of rejecting a late payment. Peak-end: a celebration when the plan is complete and the ticket card sliding in at the end.

**Q39. What did the organiser and friend each see? Walk me through the key screens.**

Organiser: seat layout with a "Make it a Pakka Plan" bar → plan page showing who's in, with "seats not held yet" → "Lock & pay for mine" → a live tracker with the seat strip filling outward → settled, with a celebration. Friend: the WhatsApp link preview → landing page with "I'm in" → "Seat held until 6:40 PM · ₹455 all-in" with "Claim & pay" → OTP → UPI → her own ticket.

**Q40. How did you handle privacy?**

Friends see first names only, never phone numbers, in line with India's DPDP Act. The phone number is used only to verify the person and issue their ticket.

## 6. Edge cases, trust and risk

**Q41. What happens when a friend doesn't pay?**

Ten minutes before the deadline, the organiser is warned and can cover the remaining seats (₹910 for two in the demo). If he doesn't, unpaid seats are released back to public sale at the deadline, and nobody is charged for them. Because seats fill outward, the released seats are always at the end of the row, so the group still sits together. In the demo, Karan never pays and G8 is released.

**Q42. What if someone is mid-payment at the deadline?**

A grace period of up to 10 minutes keeps their seat while the bank confirms. The screen says "Please don't pay again", because a double payment is the worst outcome. In the demo, Neha pays in the grace period and gets G7.

**Q43. What if the payment lands after the seat was released?**

It's refunded automatically to the original UPI method within 3–5 days, and the screen says exactly that. No support ticket needed.

**Q44. How did you decide which edge cases to design?**

I ranked them by harm, money cases first: double payment, payment after release, the organiser cancelling during the hold, then seat and eligibility cases. The top five are on slide 14; the full ranked table and state diagrams for the plan, each seat and each friend are on the Flows & states page.

**Q45. How does this not get abused? What stops someone holding seats to block them?**

The principle is: make holding accountable, not cheap or risk-free. A hold costs a real ticket. Holds only run on shows under 60% sold and more than 3 hours away, so they never touch hot inventory. Theatres opt in and set a per-show cap on unpaid held seats (for example 12); only unpaid seats count. One active plan per phone number, and OTP on every friend payment, stop bots and multi-account abuse. If the organiser cancels their ticket, every held seat is released instantly.

**Q46. What does the user see when Pakka Plan isn't available?**

The bar explains why in plain words, "Group hold isn't available for fast-filling shows" or "Group holds for this show are full right now", and they can always book normally. I never hide the reason, and I never fake scarcity.

## 7. Design system and prototype craft

**Q47. How did you keep BookMyShow's visual DNA?**

I captured 10 screens from the BookMyShow Android app on my phone and extracted the visual language before building anything: the coral-red accent (#DC354B), the dark navy header (#333545), Roboto, the seat-map conventions and the fee breakdown. Those became tokens and components. I didn't change BookMyShow's colours, which the brief asked for.

**Q48. You added new seat states. How did you make sure they fit?**

Pakka Plan needs states BookMyShow doesn't have: in group block, held, confirmed and released. I derived them from the existing palette instead of inventing a brand colour: amber for held, blue for in-group, BookMyShow's own green for available and confirmed. Each state is also named in the seat legend and the status chips, so the meaning never depends on colour alone.

**Q49. How is the design system structured?**

Variables in layers: Primitives (raw colours), Color (semantic aliases such as text/primary or seat/held), Spacing and Radius. Text styles are named by role (Heading, Body, Caption, Price). Components are built in dependency order and bound to the variables, with variants: Seat, Seat Strip, Status Chip, Group Bar (Available, BusyShow, QuotaFull), Person Row, Deadline Pill, OTP Input, Ticket Card and so on, about 25 in all. The prototype uses only instances, so a token change updates every screen.

**Q50. Why did you build a design system for a 48-hour task? Isn't that over-investing?**

It saved time, it didn't cost it. Around 30 prototype screens share the same seat strip, chips and bars, and they change state constantly. Building them as components with variants meant one fix propagated everywhere, and the states stayed consistent across the organiser and friend flows. I kept it lean: no pixel-perfect cloning, only the components the flows needed.

**Q51. Tell me about the prototype. What interactions did you prioritise?**

Two flows, organiser and friend, each with a starting point. I used Smart Animate where state change is the message: the seat strip going from not held to held, seats filling outward, and the ticket card sliding in. Overlays for sheets with a 50% scrim. Failure and guardrail screens (busy show, quota full, payment after release) are wired as branches, so a reviewer can see what goes wrong, not only the happy path.

**Q52. What's on the Flows & states page, and why build it separately from the prototype?**

The prototype shows one story; the flows page shows the logic. It has an end-to-end swimlane, state diagrams for the plan, a seat and a friend, the eligibility decision tree, the ranked edge-case table, the demo timeline and every message users receive. It's what an engineer or PM would build from.

## 8. Business, metrics and Navi fit

**Q53. Why would BookMyShow build this? Why would theatres agree?**

For BookMyShow: every payment is a normal ticket sale with its normal convenience fee, no money passes between users, and plans that never happen today become bookings (60% have avoided organising because of the effort). For theatres: holds only run on shows that are under 60% sold, so it fills seats that would likely go empty, never hot ones, and theatres opt in and set their own cap. Finance says yes because there's no wallet, no float and no refund-the-organiser logic.

**Q54. How much revenue will it make?**

I deliberately didn't forecast a number, because with 20 survey responses any figure would be invented. Instead the case study proposes a pilot against a control group to measure the real lift. That's a more honest answer than a made-up projection.

**Q55. How would you measure success?**

The north-star metric is extra confirmed group tickets compared with a control group, which tests assumption A6: does it add bookings rather than move them. Supporting signals: how many plans reach the lock, the share of held seats that get paid versus released, time from lock to fully paid, and friend payment completion on the web link. Guardrails protect theatres and users: unsold inventory on pilot shows, refunds after release, and support contacts.

**Q56. What would the pilot look like?**

A few opted-in theatres, eligible shows only, A/B against normal checkout. Test the four riskiest assumptions first: can groups pay within ~30 minutes, will friends pay through a browser link, will theatres accept 30-minute holds (with 10 minutes as the fallback), and does it add bookings.

**Q57. This is a Navi interview. Why does this problem matter to a fintech?**

At its core this is a payments problem: splitting one shared expense into individual, trusted payments without one person acting as the bank. That's exactly Navi's territory. Each friend makes their own UPI payment, so one group booking becomes several UPI transactions. The design principles transfer directly: one all-in number, UPI preselected, no hidden charges, automatic refunds, and clear language about what is held, charged or refunded.

**Q58. How would you apply this thinking inside Navi's product?**

The same pattern, commit for free, the first payer locks it, everyone pays their own share, unpaid shares release cleanly, works for any group expense with a deadline: trips, event tickets, shared bills. And the same trust rules apply: name the exact amount up front, never fake urgency, and make refunds automatic.

## 9. Reflection and tough questions

**Q59. What would you do differently with more time?**

Run the interviews before ideating, not just recruit for them, so the "why" behind the numbers shapes the concepts. Test the hi-fi prototype with real groups over WhatsApp, not just individuals, because the experience is social. And talk to one theatre operations manager about 30-minute holds, since that's the assumption most likely to kill the idea.

**Q60. What's the weakest part of your solution?**

The organiser still pays first. That's deliberate (it makes holds accountable), but it means Rohan fronts ₹455, and ₹910 more if he covers two friends. The research says the money itself bothers only 20%, so I accepted that trade-off. The second weakness: friends can't choose their exact seat, which I haven't tested.

**Q61. What's still unvalidated?**

Six assumptions, A1–A6. The four to test first: groups can pay within ~30 minutes, friends will pay through a browser link with OTP, theatres accept 30-minute holds, and it adds bookings rather than shifting them. Also not designed yet: "Me + 1", where a friend pays for a second seat.

**Q62. What if theatres say 30 minutes is too long?**

The design already has a fallback: 10 minutes, paired with the fact that friends have already said "I'm in" before the lock, so the hold only covers paying time, not deciding time. That split between deciding and paying is what makes a short hold workable.

**Q63. Isn't this just Splitwise inside BookMyShow?**

No. Splitwise tracks a debt after someone has already paid. Pakka Plan prevents the debt from existing: nobody pays for anyone else, and each friend buys their own ticket. It also solves the seat problem, which a bill-splitting tool can't.

**Q64. What if the group is only two people, or eight?**

Two people rarely have the coordination problem, so it's not offered. Above six, one plan would tie up too much inventory and break the one-row promise; the group can make two plans or book normally. Both limits are tunable after the pilot.

**Q65. You used a real film and poster. The brief said not to.**

Fair point, and I flag it in the case study. I switched to *Kabhi Khushi Kabhie Gham* so the story felt real and Indian for the reviewer. For a shipped version, artwork comes from BookMyShow's licensed catalogue anyway.

**Q66. If you had to cut the scope in half, what would you keep?**

The core loop: "I'm in" → organiser locks by paying → friends pay their own → release at the deadline. Plus the two guardrails that protect theatres: under 60% sold and the per-show cap. I'd cut the grace period and the cover option to phase 2, and handle late payments with a simple automatic refund.

**Q67. What did you learn about your own process?**

That the strongest decisions came from letting the data overrule my first instinct. I started out thinking this was a money problem; the survey said it was a commitment problem. Writing hypotheses before looking at the data is what made that visible.

**Q68. Do you have questions for us?**

Have two ready, for example: "How does Navi decide between solving a problem in-product versus through partnerships, like UPI with merchants?" and "How do designers here work with research: is there a research team, or do designers run their own studies?"
