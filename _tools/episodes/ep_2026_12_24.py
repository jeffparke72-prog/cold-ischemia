"""Christmas Eve special, Thursday Dec 24, 2026: Still Here."""
import json, os
CH = []; S = []
def ch(id, title): CH.append({"id": id, "title": title, "scenes": []})
def flush(): CH[-1]["scenes"].extend(S); S.clear()
def sc(id, kicker, title, v, say, src="", **kw):
    d = {"id": id, "kicker": kicker, "title": title, "v": v, "src": src, "say": " ".join(say.split())}; d.update(kw); S.append(d)

ch("x0", "Still here")
sc("x0s1", "Christmas Eve", "Still here",
   {"t": "title", "h": "Still Here", "sub": "A Christmas Eve hour for patients and care partners"},
   """Good evening, and thank you for spending part of Christmas Eve here. I know what it can take to show up tonight. For some of you,
   this evening is crowded with family and wrapping paper and a kitchen that smells like cinnamon and roasted onions. For others, it's quiet in a way
   that sits heavy on the chest, with an empty chair at the table or a phone that never rang. Maybe you're watching from a recliner with a blanket over your legs,
   or from a hospital room where the lights never fully dim. Wherever you are, this hour isn't about fixing anything. There's no homework tonight
   and no checklist you have to finish. It's an hour to look back honestly at the year, to borrow some hard-earned wisdom from three unlikely teachers,
   and to recognize something that rarely gets said out loud: you are still here.""")
sc("x0s2", "Tonight", "What we'll do with this hour",
   {"t": "flow", "steps": ["Look back honestly", "Freud: carrying loss", "Pavlov: what the body learns", "Skinner: arranging the room", "Still standing"], "hi": -1},
   """Here's how we'll spend the hour. First, a plain look back at this year: where the health system let individual people down,
   and where, sometimes, it held them up. Then we'll spend time with three of the most famous names in psychology, Sigmund Freud, Ivan Pavlov,
   and B. F. Skinner. Not as textbook names, but as human beings who each faced illness, fear, or upheaval and kept working.
   Each of them left us one practical idea about resilience, and each idea is something you can use tomorrow morning.
   And we'll finish with the people this hour is dedicated to: everyone still standing, and everyone who stood beside someone else this year.""")
sc("x0s3", "Why these three", "Psychology from the inside",
   {"t": "split", "l": {"h": "What they're known for", "items": ["Freud: the unconscious", "Pavlov: the conditioned reflex", "Skinner: reinforcement"]},
    "r": {"h": "What they lived", "items": ["Sixteen years as a cancer patient", "A flood that upended his lab", "A final year with leukemia"]}},
   """You might wonder why a patient advocacy foundation would spend Christmas Eve with three psychologists who never worked in kidney care.
   Here's why. Each of them is remembered for a big theory. But each also lived through something that put his own ideas to the test.
   Freud spent his last sixteen years as a cancer patient. Pavlov watched a flood upend years of careful work in his laboratory. Skinner spent his final year with leukemia,
   and kept writing until the day before he died. Their theories have been argued over for a century, and some parts haven't held up.
   But the practical lessons each one leaves are durable, and they fit the life of a patient or care partner surprisingly well.""")
flush()

ch("x1", "The year, honestly")
sc("x1s1", "Where it failed", "Where the system let people down",
   {"t": "checklist", "items": ["Patients parked as inactive without being told", "Listings set so no offer could realistically arrive", "Offer-decline notices dropped from the final Medicare rule", "A national status-notice rule still not confirmed in place", "Families left to piece the process together alone"]},
   """Let's start with honesty, because comfort built on pretending doesn't hold. This year, more of what happens behind the curtain came into view.
   In December 2025, the federal agency overseeing the transplant network described patients listed with settings so narrow that a realistic offer could almost never arrive,
   while their status said active. The national proposal to require a letter whenever a patient is made inactive went through public comment and back to committee.
   And when Medicare finalized new transparency rules in May, a proposal to tell patients about organ offers declined on their behalf was dropped after hospital groups objected.
   Behind each of those sentences are individual people who waited without knowing, and care partners who spent hours on hold trying to find out.""",
   src="HRSA letter to the OPTN Board, Dec 18, 2025; CMS IOTA final rule, 2026; American Hospital Association, May 29, 2026")
sc("x1s2", "Where it held", "Where it held people up",
   {"t": "checklist", "items": ["Medicare patients at IOTA hospitals now get status-change notices", "Dialysis teams and nephrologists get copies", "Kidney waiting-time reviews required to be completed", "Procurement organizations graded and some decertified", "A national patient line with longer hours"]},
   """And it's just as important to name where the system held. Starting July first, hospitals in Medicare's IOTA model must tell waitlisted Medicare patients within ten days
   when they become ineligible for offers, with the reason and a path back, and must tell their dialysis team and nephrologist too.
   Kidney programs were required to finish reviewing candidates for waiting-time credit tied to the old race-based kidney formula, with a deadline this past September.
   Procurement organizations are now graded on performance, and the government moved to decertify at least one of them this year.
   Even the national patient services line expanded its hours into the early evening. None of this is enough. But each one exists because people kept asking, kept writing, and refused to go away.""",
   src="CMS IOTA PY2 final rule, 2026; OPTN eGFR modification policy, effective Sept 10, 2025; OPTN Patient Information Letter, Feb 6, 2026")
sc("x1s2b", "On the calendar", "The year in five dates",
   {"t": "timeline", "ev": [["May 28", "Medicare finalizes IOTA updates, including status-change notices"], ["Jul 1", "Those notices begin at IOTA hospitals"], ["Aug 5", "HHS begins decertifying a procurement organization"], ["Sep 11", "Deadline for kidney waiting-time review notices"], ["Nov 13–Dec 28", "Public comment on how organs are recovered after circulatory death"]]},
   """If you like to see a year on a calendar, here it is in five dates. On May twenty-eighth, Medicare finalized changes to its kidney transplant payment model,
   including the new status-change notices. On July first, those notices began at participating hospitals. On August fifth, the federal government began decertifying
   a procurement organization, something that almost never happened in the decades before. September eleventh was the deadline for kidney programs to finish sending
   waiting-time review notices tied to the old race-based kidney formula. And right now, through December twenty-eighth, the public can comment on national policy
   about how organs are recovered after circulatory death. That last one is still open as we speak. If you have something to say, you have four days.""",
   src="CMS IOTA final rule, 2026; OPTN eGFR modification policy; OPTN public comment, Nov 13–Dec 28, 2026")
sc("x1s3", "The quiet part", "What no report measures",
   {"t": "title", "h": "What no report measures", "sub": "The unpaid work of patients and care partners"},
   """Here's what no annual report measures. It doesn't count the care partner who learned to read lab results at the kitchen table after a full workday,
   or who memorized the names of medications that sound like small planets. It doesn't count the patient who drove themselves to treatment in the dark,
   three mornings a week, all year long, and still showed up for a grandchild's recital. It doesn't count the phone calls, the folders, the spreadsheets,
   the hours on hold, the arguments with insurance, the quiet mornings of deciding to try again. Tonight, we count those. They were real work.
   Some of the most important work done in this country this year was done by people who were never paid for it and rarely thanked for it.""")
sc("x1p1", "Live pulse", "Quick pulse",
   {"t": "title", "h": "Live pulse", "sub": "Your answer goes to the Foundation"},
   """Let me ask you something, and your answer goes to the Foundation. Looking back on this year, what carried you through the hardest stretch?""",
   poll={"p": "Looking back on this year, what carried you through the hardest stretch?",
         "o": ["Family or friends", "Faith or a sense of purpose", "My own stubbornness", "A care team member who went the extra mile"]})
flush()

ch("x2", "Freud: the work of carrying loss")
sc("x2s1", "A patient himself", "Thirty-three operations",
   {"t": "stat", "n": 33, "suf": "", "cap": "operations Sigmund Freud underwent for cancer of the mouth and jaw over 16 years, 1923 to 1939"},
   """Most people know Sigmund Freud as the man with the couch and the cigar. Fewer know he spent the last sixteen years of his life as a chronic patient.
   In 1923, at sixty-seven, he was found to have cancer of the mouth. His biographer counted thirty-three operations over the following sixteen years,
   plus repeated radiation treatments. In one operation, surgeons removed the right side of his upper jaw and palate. To eat and speak he wore a large prosthesis, a kind of oversized denture
   that sealed his mouth from his nasal cavity. He and his family called it the monster, and his speech was never the same.
   And through all of it, he kept seeing patients, writing, and thinking. He wasn't a saint about it. He kept smoking cigars, against every warning. He was a patient, with a patient's contradictions.""",
   src="Ernest Jones, via TIME, 1957; Freud Museum London; Hektoen International, 2022")
sc("x2s1b", "Sharing an existence", "Living alongside, not only fighting",
   {"t": "quote", "q": "My dear old cancer…", "by": "Sigmund Freud, describing the illness he lived with for sixteen years (Hektoen International)"},
   """Near the end, Freud referred to his illness with a strange tenderness. He called it his dear old cancer, with which he'd been sharing his existence for sixteen years.
   I'm not asking anyone to feel tender about their disease. But there's something in that phrase worth holding. We talk about illness almost entirely in the language of war:
   battles, fights, warriors, losing and winning. Sometimes that language helps. Other times it makes every bad lab result feel like a personal defeat.
   Freud's phrase offers another way of seeing it: an unwanted companion you share a life with, that you manage, resent, outwit, and work around, while you keep living.
   On the hard days, you're not losing a war. You're sharing your existence with something difficult, and you're still the one living it.""",
   src="Hektoen International, 2022")
sc("x2s2", "Mourning as work", "Grief is labor",
   {"t": "split", "l": {"h": "What Freud saw", "items": ["Grief is a kind of work", "It takes time and energy", "It moves through memory, piece by piece"]},
    "r": {"h": "What that means tonight", "items": ["Tiredness after loss is real", "Slowness isn't failure", "Holidays bring the work to the surface"]}},
   """In 1917, Freud wrote a short essay called Mourning and Melancholia. One of its most useful ideas is that grief is work. He used the phrase the work of mourning.
   His point was that a mind has to revisit a loss, memory by memory, before it can carry it differently. That takes time, and it takes energy.
   Why does that matter for you tonight? Because many of you are grieving things that aren't deaths. The health you had. The career you planned.
   The travel you postponed. The version of your marriage before one of you became the patient and the other became the caregiver.
   If you feel tired in a way sleep doesn't fix, that may be the work of mourning, and it is real work. Holidays bring it to the surface,
   because they're built on memory. Being slow right now isn't weakness. It's the work.""",
   src="Sigmund Freud, Mourning and Melancholia, 1917")
sc("x2s2b", "When grief turns inward", "Heavy, or hopeless?",
   {"t": "split", "l": {"h": "Grief", "items": ["The world feels emptier", "Waves that come and go", "Room for moments of warmth"]},
    "r": {"h": "When to get help", "items": ["Feeling worthless, not just sad", "Hopelessness that doesn't lift", "Thoughts that life isn't worth it"]}},
   """Freud drew a line in that same essay that's still useful. In ordinary mourning, he wrote, it's the world that feels poorer and emptier.
   In what he called melancholia, what we'd now often call depression, it's the person's sense of themselves that empties out.
   Here's why that matters tonight. Sadness at the holidays is normal, especially in a year like this one. But if the heaviness turns into feeling worthless,
   or hopelessness that doesn't lift for weeks, or thoughts that life isn't worth living, that's not something to carry alone or simply wait out.
   Depression is common in people living with kidney disease and in the people caring for them, and it's treatable. Tell your care team.
   And if you ever feel unsafe, in the United States you can call or text nine eight eight, any hour, including tonight.""",
   src="Sigmund Freud, Mourning and Melancholia, 1917; 988 Suicide and Crisis Lifeline")
sc("x2s3", "A temporary shelter", "When denial helps, and when it doesn't",
   {"t": "split", "l": {"h": "Shelter", "items": ["Not reading the lab report tonight", "Laughing at a terrible prosthesis", "Taking one day off from the fight"]},
    "r": {"h": "Trap", "items": ["Not opening the insurance letters for months", "Skipping appointments to avoid bad news", "Never asking about your status"]}},
   """Freud and his daughter Anna, who later wrote a whole book on the subject, described the ways a mind protects itself, things like denial, humor, and keeping busy.
   Here's the practical lesson. Those protections aren't the enemy. Choosing not to read a lab report on Christmas Eve is shelter. Calling your prosthesis the monster,
   the way Freud's family did, is humor doing its job. Taking one day off from fighting with a billing office is wise. The trouble starts when a shelter becomes a place you live.
   When the envelope from the insurer stays sealed for three months. When appointments get skipped because the news might be bad.
   So tonight, give yourself shelter. Then pick a date, a specific one, when you'll open the envelope. Shelter with an exit is how people carry hard things for years.""")
sc("x2s4", "For care partners", "Grief that starts early",
   {"t": "checklist", "items": ["Grieving someone who is still here is common", "It can arrive alongside love and anger", "Saying it aloud to one person helps", "It doesn't mean you've given up"]},
   """Care partners, this is for you. Many caregivers grieve the person they love while that person is still sitting across the table.
   You may grieve the plans you made together, the ease you used to have, the role you used to play in their life before you became the scheduler, the driver, the advocate.
   That grief can arrive tangled with love, with exhaustion, even with anger, and then with guilt about the anger. None of that makes you a bad partner.
   It makes you someone doing two kinds of work at once. One thing that helps, and it sounds almost too simple, is saying it aloud to one trusted person.
   Not to fix it. Just so it isn't carried alone. Grieving what's changed doesn't mean you've given up on what's ahead.""")
sc("x2s5", "Checkpoint", "Reflect",
   {"t": "title", "h": "Checkpoint", "sub": "Freud's useful idea"},
   """A gentle checkpoint.""",
   q={"p": "What practical idea about grief comes from Freud's 1917 essay Mourning and Melancholia?",
      "o": ["Grief should be finished within a month", "Grief is a kind of work that takes time and energy", "Grief only follows a death", "Talking about grief makes it worse"],
      "a": 1, "why": "Freud described the work of mourning: a mind revisits a loss piece by piece before it can carry it differently. That takes time and energy, which is why exhaustion after loss is real."})
flush()

ch("x3", "Pavlov: what the body learns")
sc("x3s1", "The flood", "Leningrad, 1924",
   {"t": "flow", "steps": ["Years of careful training", "The 1924 flood", "A terrifying ordeal for the dogs", "Learned responses disturbed", "Each dog reacts differently"], "hi": 1},
   """Ivan Pavlov won a Nobel Prize in 1904 for his work on digestion, and then spent decades studying how dogs learn to link a signal with what comes next.
   In 1924, a great flood hit his city, then called Leningrad, and the laboratory's dogs lived through a terrifying ordeal.
   Afterward, some of them showed what Pavlov called experimental neuroses. Responses they had learned carefully over long periods were disturbed.
   In his own lectures, Pavlov described the flood as one of those violent changes in the conditions of life that can disturb an animal's nervous system.
   It became one of his best-known accidental findings: a single overwhelming event can scramble what a living creature has learned to expect.""",
   src="Pavlov, Conditioned Reflexes, Lecture 23 (1927, trans. Anrep); Boakes, Pavlov's Legacy, Cambridge University Press, 2023")
sc("x3s2", "Not everyone the same", "The same flood, different dogs",
   {"t": "checklist", "items": ["Some dogs: severe, prolonged disorders", "Some dogs: slight, fleeting disorders", "Some dogs: practically unaffected"]},
   """And here's the part that speaks to anyone who has ever compared themselves to another patient. Pavlov observed that one and the same shock
   caused severe and prolonged disorders in some dogs, only slight and fleeting ones in others, while some dogs remained practically unaffected.
   He spent years trying to understand those differences in temperament. Think about what that means for you. If the same diagnosis, the same hospital stay,
   or the same piece of bad news knocked you flat for months while someone in your support group seemed to bounce right back, that isn't a verdict on your character.
   Nervous systems differ. Histories differ. Recovery isn't a race with a single finish line. It's a path with your own shape.""",
   src="Pavlov, Conditioned Reflexes, Lecture 17 (1927, trans. Anrep)")
sc("x3s2b", "Your own flood", "What scrambled your year?",
   {"t": "checklist", "items": ["A hospital stay that broke every routine", "A move, a job loss, or a new caregiver role", "A loss that changed the whole household", "Weeks when nothing felt predictable"]},
   """So let me ask gently: what was your flood this year? For some of you it was a hospital stay that broke every routine you'd built. For others,
   a job loss, a move, or stepping into a caregiver role you never expected. For some, a death that rearranged the whole household.
   Pavlov's dogs didn't recover by pretending the flood never happened. Their routines had to be rebuilt in a changed world.
   If your routines are scrambled tonight, you're not failing. You're in the aftermath of a flood. And the job in the aftermath isn't to get back to exactly where you were.
   It's to rebuild something steady enough to stand on, one piece at a time, in the world as it is now.""")
sc("x3s3", "Why the clinic smell matters", "Your body learned the cues",
   {"t": "split", "l": {"h": "What the body links", "items": ["A hospital smell", "A phone number on the screen", "A waiting-room chair", "The day before results"]},
    "r": {"h": "What it can trigger", "items": ["A racing heart", "A knot in the stomach", "Dread before anything happens", "Trouble sleeping"]}},
   """Pavlov's core discovery was simple: when a signal reliably comes before something important, the body begins to react to the signal itself.
   Patients know this in their bones, even if they've never heard Pavlov's name. The smell of a particular hand soap. The ring of the transplant office number on your phone.
   The chair in the waiting room. The day before lab results come back. Your heart races, your stomach knots, and nothing has even happened yet.
   That isn't weakness or imagination. That's learning. Your body paired those cues with hard moments, over and over, and it learned them well.
   And here's the hopeful part of Pavlov's work: what is learned can be weakened, and new pairings can be built. Not overnight, and not by willpower alone,
   but deliberately, a little at a time.""")
sc("x3s4", "Learning, used for good", "The body can learn to help, too",
   {"t": "stat", "n": 30, "suf": "", "cap": "kidney transplant recipients in a 2018 study that paired their anti-rejection medicine with a distinctive taste"},
   """And the most surprising chapter of Pavlov's legacy may involve the very patients who come to this foundation. In 2018, researchers in Germany
   published a study in the Proceedings of the National Academy of Sciences with thirty kidney transplant recipients. During a learning phase,
   each patient took their usual anti-rejection medicine together with a distinctive flavored drink. Later, the drink was paired with placebo pills.
   The researchers measured immune cell activity, and found that the learned association alone produced a measurable immunosuppressive effect.
   They called it a proof of concept, and it's early science, not a treatment. Nobody should change a single dose because of it. But think about the message.
   The same machinery that learns fear can learn to help.""",
   src="Kirchhof J et al., Proceedings of the National Academy of Sciences, 2018")
sc("x3s5", "Pavlov's practical lesson", "By gradual stages",
   {"t": "quote", "q": "A difficult task should be approached by gradual stages.", "by": "Ivan Pavlov, Conditioned Reflexes, 1927 (trans. G. V. Anrep)"},
   """Pavlov left us a sentence that fits a waiting list better than almost anything written about one. He wrote that experience had taught them
   a difficult task should be approached by gradual stages. Not all at once. In stages. So if the holidays have scrambled your routines,
   like the flood scrambled those dogs' learning, don't try to rebuild everything in January. Rebuild one cue at a time.
   Pair the dreaded phone call with something steady: a particular chair, a cup of tea, a care partner sitting beside you.
   Pair the day before results with a short walk at the same time and along the same route. You are teaching your body, gently, that hard moments
   can arrive alongside safe ones. That's not a trick. It's how learning works.""",
   src="Pavlov, Conditioned Reflexes, Lecture 23 (1927)")
flush()

ch("x4", "Skinner: arranging the room")
sc("x4s1", "The last speech", "Eight days",
   {"t": "timeline", "ev": [["1983", "Writes Enjoy Old Age: A Program of Self-Management"], ["1989", "Learns he has leukemia"], ["Aug 10, 1990", "Accepts a lifetime award and speaks for about 15 minutes"], ["Aug 17, 1990", "Finishes his last article from a hospital bed"], ["Aug 18, 1990", "Dies at 86"]]},
   """B. F. Skinner is famous for pigeons, boxes, and the science of reinforcement, the idea that behavior is shaped by what follows it.
   Less known is how he lived his last year. Skinner learned he had leukemia in 1989. On August tenth, 1990, he stood before his colleagues at the American Psychological Association
   convention in Boston, accepted an award for lifetime contribution to psychology, and spoke for about fifteen minutes about his work.
   A week later, in the hospital, he was putting finishing touches on his last journal article. He died the next day, August eighteenth, at eighty-six.
   Whatever you think of his theories, that's a portrait of a man who kept arranging his days around the work that mattered to him, right to the end.""",
   src="Encyclopedia of Social Sciences entry, Skinner; The Scientist obituary, 1990; Seattle Times, Aug 27, 1990")
sc("x4s2", "Self-management", "Change the room, not the willpower",
   {"t": "checklist", "items": ["Put the pill box where the coffee is", "Leave the appointment card on the keys", "Set the phone alarm with a name, not a beep", "Keep the questions list in the car", "Make the hard call from the same chair, same hour"]},
   """Years before his illness, Skinner co-wrote a small book called Enjoy Old Age: A Program of Self-Management. Its core idea is wonderfully practical:
   instead of relying on willpower, arrange your surroundings so the right behavior is easier. If you forget things, don't scold yourself. Put a cue where you can't miss it.
   For patients and care partners, that looks like this. The pill box sits next to the coffee maker. The appointment card rides on the car keys.
   The phone alarm has a name, take the evening medicine, instead of an anonymous beep. The list of questions lives in the glove box.
   And the hard phone call to the billing office always happens from the same chair at the same hour. You're not weak if you need cues.
   Skinner, one of the most disciplined people of his century, built his life on them.""",
   src="Skinner BF & Vaughan ME, Enjoy Old Age: A Program of Self-Management, Norton, 1983")
sc("x4s2b", "Shaping", "Tiny steps count",
   {"t": "flow", "steps": ["Walk to the mailbox", "Walk to the corner", "Five minutes", "Ten minutes", "Around the block"], "hi": 0},
   """Skinner had a word for building a hard behavior out of easy pieces: shaping. Instead of waiting for the whole goal to appear and rewarding it,
   you reward each small step in the right direction, and each step becomes the starting line for the next. For a patient who's lost strength this year,
   that might mean walking to the mailbox on Monday, to the corner on Wednesday, five minutes on Friday, ten the following week.
   Each one counts. Each one gets noticed. The same idea works for paperwork you've been dreading. Step one isn't finish the insurance appeal.
   Step one is find the letter. Step two is read the first page. Big changes are built from pieces small enough to do on a tired day.""")
sc("x4s3", "Reinforcement", "Reward the effort, not only the outcome",
   {"t": "split", "l": {"h": "Outcomes you can't control", "items": ["When the call comes", "What the biopsy shows", "Whether a kidney is accepted"]},
    "r": {"h": "Efforts you can reward", "items": ["I sent the status letter", "I made the dreaded call", "I took a walk on a bad day"]}},
   """Skinner's central finding was that behavior grows when it's followed by something rewarding. Here's the problem for patients:
   the biggest rewards in this journey, the call, the good biopsy, the accepted organ, are outside your control and can be years away.
   If the only thing you ever celebrate is the outcome, your daily efforts go unrewarded for a very long time, and anyone's motivation would fade.
   So reward the effort. You sent the status letter: that's worth a favorite meal. You made the call you'd been dreading for a week: that's worth an hour of something you love.
   Care partners, notice each other's efforts out loud. Thank you for sitting on hold for forty minutes today is a reinforcement.
   It sounds small. Skinner would tell you it's how lasting behavior is built.""")
sc("x4s3b", "Why you keep checking the phone", "The unpredictable reward",
   {"t": "split", "l": {"h": "What unpredictability does", "items": ["Rewards that arrive at random", "Make checking very persistent", "The phone becomes a slot machine"]},
    "r": {"h": "What helps", "items": ["Fixed times to check messages", "Loud ringtone for the program's number", "Permission to stop checking in between"]}},
   """Skinner also studied what happens when rewards arrive unpredictably, sometimes after one try, sometimes after fifty. He found that unpredictable rewards
   produce some of the most persistent behavior of all. It's the same pattern that keeps people pulling a slot machine lever.
   Now think about waiting for a call that could come any minute of any day, for years. Of course you check your phone constantly.
   Of course your stomach drops at every unknown number. That's not a flaw in you. It's how unpredictable rewards shape any living creature.
   What helps is giving that pattern some structure. Assign the program's number a loud, unique ringtone so you'll never miss it,
   and then give yourself permission to stop checking in between. Check messages at set times. Let the ringtone do the watching for you.""")
sc("x4s4", "Checkpoint", "Reflect",
   {"t": "title", "h": "Checkpoint", "sub": "Skinner's useful idea"},
   """One more gentle checkpoint.""",
   q={"p": "What was the core practical idea of Skinner's book Enjoy Old Age?",
      "o": ["Rely on willpower alone", "Arrange your surroundings so the right behavior is easier", "Avoid routines entirely", "Let doctors manage every detail"],
      "a": 1, "why": "Skinner's self-management approach swaps willpower for design: cues and arrangements that make the right action the easy one, like keeping the pill box beside the coffee maker."})
flush()

ch("x5", "Three practices for the new year")
sc("x5s1", "Putting it together", "Name it, pair it, arrange it",
   {"t": "flow", "steps": ["Name it (Freud)", "Pair it (Pavlov)", "Arrange it (Skinner)"], "hi": -1},
   """Let's gather what these three very different men leave us. From Freud: name it. Grief, fear, and exhaustion carried silently grow heavier;
   named, to yourself or one trusted person, they become work you can pace. From Pavlov: pair it. Your body has learned to dread certain cues,
   and it can learn new pairings, gradually, by placing steady, safe things beside hard moments. From Skinner: arrange it.
   Don't depend on willpower when you're tired and frightened. Put the cues in the room, and reward the effort, not just the outcome.
   None of these men had an easy road. Each kept working inside an illness or an upheaval. That's not a demand that you do the same.
   It's evidence that people can keep living full, meaningful lives in the middle of very hard things.""")
sc("x5s2", "Tonight", "A short reflection",
   {"t": "checklist", "items": ["One hard thing I carried this year", "One person who carried part of it with me", "One effort I'm proud of, regardless of the outcome", "One thing I'll put down for tonight"]},
   """Before we close, take sixty seconds. You don't have to write anything down, though you can. Think of one hard thing you carried this year.
   Now think of one person who carried part of it with you, and decide whether you'll tell them so before the week ends.
   Think of one effort you're proud of, no matter how it turned out. A letter you sent. A conversation you finally had. A day you got out of bed when your body begged you not to.
   And finally, choose one thing you'll set down for tonight. Not forever. Just for tonight. The fight will still be there on Monday,
   and so will this foundation, ready to help you pick it back up.""")
sc("x5p2", "Live pulse", "Quick pulse",
   {"t": "title", "h": "Live pulse", "sub": "Your answer goes to the Foundation"},
   """A last pulse, and it shapes what this foundation focuses on in the new year. Which of tonight's three practices will you try first?""",
   poll={"p": "Which of tonight's practices will you try first?",
         "o": ["Name it: say the hard thing to one person", "Pair it: build a calmer routine around a dreaded moment", "Arrange it: set up cues at home", "Reward the effort, not only the outcome"]})
sc("x5s3", "For two", "A ten-minute debrief",
   {"t": "checklist", "items": ["What was hardest this week?", "What did you do that I noticed and appreciated?", "What's one thing I can take off your plate?", "What's one thing we'll look forward to?"]},
   """Here's a practice for patients and care partners who share the load. Once a week, sit down for ten minutes. Not about medications or appointments.
   About each other. Take turns with four questions. What was hardest for you this week? What did you do that I noticed and appreciated?
   What's one thing I can take off your plate? And what's one thing we'll look forward to, even something small, like a favorite meal or a drive to see the lights?
   Notice how that uses all three of tonight's teachers. You name what's hard, as Freud would suggest. You pair a steady, warm ritual with a stressful stretch of life,
   as Pavlov would recognize. And you reward effort out loud, the way Skinner taught. Ten minutes. Same time every week.""")
sc("x5s4", "Gratitude, aimed well", "The people who held you up",
   {"t": "checklist", "items": ["A technician who learned how you like things", "A coordinator who returned the call", "A nurse who explained it twice", "A neighbor who drove", "A stranger who signed a donor card"]},
   """One more thing to consider over the next few days. Think of someone inside the system who held you up this year. A technician who learned exactly how you like things done.
   A coordinator who actually called back. A nurse who explained the same thing twice without a sigh. A pharmacist who found a cheaper option. A neighbor who drove you at dawn.
   Write that person three sentences. What they did, what it meant, and thank you. In a system that measures people by numbers and audits,
   a specific, written thank-you is rare, and it travels. People keep those notes in drawers for years. And when you're the one asking for help next time,
   you'll already have a relationship built on something better than frustration.""")
flush()

ch("x6", "Dedicated to everyone still standing")
sc("x6s1", "Dedication", "Still standing",
   {"t": "title", "h": "Dedicated to everyone still standing", "sub": "And to everyone who stood beside them"},
   """This hour is dedicated to everyone still standing. To the patient who heard a hard number this year and kept asking questions anyway.
   To the care partner who became a nurse, a secretary, a driver, and a negotiator without ever applying for any of those jobs.
   To the donor families who said yes on the worst day of their lives, and to the living donors who walked into an operating room for someone else.
   And to those we lost this year, whose names are spoken at tables tonight, and whose fights changed the people who loved them.
   The system will keep being measured in numbers. Tonight, we measure in people. And by that measure, the strongest thing in this whole system is you.""")
sc("x6s1b", "If you're alone tonight", "You're not invisible",
   {"t": "checklist", "items": ["Call or text one person tonight, even briefly", "Step outside for five minutes of air", "Leave a comment or question for the Foundation", "988 is there any hour if you feel unsafe"]},
   """If you're spending tonight alone, I want to speak to you directly for a moment. Being alone on a night built for togetherness can feel like being invisible.
   You're not. You showed up here, and that counts. Before you go to sleep, reach out to one person, even with a two-line text. Step outside for five minutes if you can,
   and feel the cold air. Use the ask button on your screen to send this foundation a message; a real person reads every one.
   And if the night turns dark in a way that frightens you, call or text nine eight eight in the United States. Any hour. Including Christmas Eve.
   There's no shame in it. Reaching out is one more thing still-standing people do.""",
   src="988 Suicide and Crisis Lifeline")
sc("x6s1c", "The empty chair", "For families who lost someone",
   {"t": "checklist", "items": ["Say their name out loud at the table", "Keep one of their traditions, or retire it kindly", "Let children ask questions", "Grief and laughter can share a room"]},
   """For families with an empty chair tonight, I won't pretend there are right words. But some families find small rituals help. Saying the person's name out loud at the table,
   so the silence doesn't have to do all the remembering. Keeping one of their traditions, the way they made the stuffing or the song they always played,
   or deciding together to retire it kindly. Letting children ask their questions, even the hard ones. And allowing laughter, because a funny memory
   isn't a betrayal of grief. It's proof of a life that was shared. If your loved one waited for an organ that never came, or gave the gift of donation,
   please know this foundation works to carry stories like theirs into the rooms where policy is made.""")
sc("x6s2", "Merry Christmas", "Next time: the coverage that covers almost nothing",
   {"t": "title", "h": "Next session", "sub": "Tuesday, December 29 · 8 PM Eastern · The Coverage That Covers Almost Nothing"},
   """Thank you for spending Christmas Eve with me. Next Tuesday, December twenty-ninth, at eight Eastern, we're back to work, looking at the medication coverage
   that begins after the thirty-sixth month and what it does and doesn't pay for. And a week from tonight, on New Year's Eve, we'll close the year together with a hopeful hour
   about what one individual patient can do inside a system that measures averages. Until then, rest if you can. Name what you're carrying. Arrange one small thing.
   And be gentle with the person in the mirror, who has come further this year than anyone gave them credit for. Merry Christmas, and good night.""",
   offer=True, link={"label": "Volunteer with the Foundation", "href": "cif-volunteer-page.html"})
flush()

OUT = {"title": "Still Here: A Christmas Eve Hour for Patients and Care Partners",
       "subtitle": "An honest look back, three unlikely teachers on resilience, and an hour dedicated to everyone still standing",
       "voice": "am_michael", "date": "2026-12-24",
       "learn": [["The year, honestly", "Where the system failed individual people, and where it held."],
                 ["Freud on carrying loss", "Why grief is work, and when shelter turns into a trap."],
                 ["Pavlov on what the body learns", "Why the clinic smell sets off dread, and how new pairings form."],
                 ["Skinner on arranging the room", "Self-management that swaps willpower for cues."],
                 ["Three practices", "Name it, pair it, arrange it."],
                 ["Still standing", "An hour dedicated to patients, care partners and donor families."]],
       "chapters": CH,
       "offer": {"enabled": True, "href": "https://payhip.com/b/c3HCL", "kicker": "For the year ahead",
                 "text": "Track your lab trend, your key dates and your waiting-time file in one place, with ready-to-send letters."}}
if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    d = os.path.join(root, "webinar", "episodes", OUT["date"]); os.makedirs(d, exist_ok=True)
    json.dump(OUT, open(os.path.join(d, "script.json"), "w"), ensure_ascii=False, indent=1)
    print("scenes", sum(len(c["scenes"]) for c in CH), "words", sum(len(s["say"].split()) for c in CH for s in c["scenes"]))
