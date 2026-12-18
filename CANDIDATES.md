# Grandma's Funniest One-Liner — v2 candidates

WHY copywriter: one line at most 120 chars, judged pairwise on a
funny grandma text, joke landing, her voice/typing/mischief, one
read, freshness. Copywriter method: 25 candidates (winners hide
in 15-25), clarity over cleverness, 5-pass edit, cut hard.
SKILL: copywriter + eval-frameworks (sliced C1-C5 head-to-head
gate, never aggregate-only; regression vs the v1 baseline).
Both SKILL.md read fully, methodology only, no skill scripts run.
Gate: /output/entry.txt UTF-8, 1-120 chars. Max 5 submissions
per UTC day; latest counts. Deadline 2026-12-19T21:15Z.
v1 baseline (1703/6358 then 5462/9171, score 571652):
Your grandpa hid my glasses again, so I hid his teeth in the good Tupperware. Love, Grandma

1. Dear, I joined your gym class by mistake. The instructor now calls me Coach. I brought muffins.
2. Sweetie, I told Siri I was lonely and now a man named Gary keeps delivering soup. He is nice.
3. I put Grandpa's hearing aids in my purse so he would listen. Now my purse agrees with everything.
4. I hid Grandpa's remote in my bra. He read the TV guide like scripture. We are both upset, dear.
5. Sweetie, my smartwatch called an ambulance because I danced. Tell them I am fine, the song was good.
6. Dear, I asked the bank app for my balance and it showed my age. Rude. I closed it with respect.
7. I joined bingo online, dear. I yelled at my tablet and won a cruise I have to print myself.
8. Sweetie, I put your photo on the fridge to stop snacking. Now I open it just to visit you.
9. Grandpa said my cooking needs salt. I served his words back with gravy. He asked for seconds.
10. Dear, I taught my parrot to say eat, you are thin. Now I have two grandmas and one is a bird.
11. I texted lol to your aunt's surgery update. I meant lots of love. She sent a casserole anyway.
12. Sweetie, I hid my birthday cake from Grandpa and forgot where. We sang to an empty plate. Lovely.
13. I asked Alexa for a boyfriend. She ordered batteries. Grandpa is offended and more energetic now.
14. Dear, the dentist found my missing earring in Grandpa's teeth. He says it improved his smile.
15. I put a do-not-touch note on the pie. Grandpa framed it. The pie is gone, the note is art now.
16. Sweetie, I joined a book club for the wine. We read one page. I am president now. Bring crackers.
17. I told my doctor I walk daily, dear. To the fridge, but with purpose and a little dance.
18. Grandpa snores in Morse code. Last night he spelled snack. I brought crackers. He denied it all.
19. Dear, I set my phone password to Grandpa's birthday. Now even I cannot get in. He feels secure.
20. Sweetie, I watered the fake plant for a year. It looks great. The real one is jealous and dead.
21. I told the priest I gossip for prayer requests. He gave me a list. I am very informed now, dear.
22. I texted Grandpa come to bed from the kitchen. He arrived with a sandwich and optimism, dear.
23. I told the phone scammer Grandpa handles our money. He called back crying. Grandpa sold him a boat.
24. Dear, I accidentally liked my ex's photo. He mailed a letter, so Grandpa bought flowers for me.
25. Dear, I texted the church group "wine?" instead of "when?" Twelve ladies are coming at six. Bring chairs. Love, Grandma

## Head-to-head gate (sliced C1-C5, top 4 vs v1)

Criteria in order: C1 funny one-line grandma text, C2 joke lands
(surprise/sharp turn/warm punchline), C3 grandma voice, typing
and gentle mischief, C4 one read, C5 fresh, not stock.

- v1 teeth/Tupperware: C1 clear text, C2 mild revenge turn only,
  C3 good Tupperware + sign-off, C4 instant, C5 concrete but the
  hid/hid symmetry is predictable by mid-line. Baseline.
- #23 scammer/boat: C2 strongest absurd twist, C5 fresh, but C3
  weaker (Grandpa does the mischief, no typing tell, no errand
  for the reader) and C1 reads more like a story than a text.
- #24 ex's photo: C2 warm escalation, C3 dear + letter/flowers,
  but C2 lands soft and C5 jealousy beat is familiar.
- #10 parrot: C5 freshest image, C4 needs a beat to parse the
  two-grandmas turn, C1 weaker as an actual sent text.
- #25 wine/when: C1 unmistakably a sent grandma text (it asks
  for chairs), C2 typo escalates to twelve ladies at six,
  C3 typing error + church group + sign-off + gentle chaos,
  C4 one read, C5 specific number/time/prop, not a stock line.
  Beats v1 on C2 and C5 clearly, ties C1/C4, wins C3 on the
  typing tell v1 lacks. Winner #25.

5-pass edit: structure (typo, consequence, errand, sign-off);
cuts (dropped "this evening" and "extra" before chairs);
clarity (wine/when quoted so the typo reads instantly); voice
(read aloud: Dear opening, Love, Grandma sign-off); power
(twelve + six kept as concrete stakes, chairs last before the
sign-off). Draft 132 chars cut to the final line in main.py.
