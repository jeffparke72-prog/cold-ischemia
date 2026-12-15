"""New Year's Eve special, Thursday Dec 31, 2026: The Year Ahead Is Ours."""
import json, os
CH = []; S = []
def ch(id, title): CH.append({"id": id, "title": title, "scenes": []})
def flush(): CH[-1]["scenes"].extend(S); S.clear()
def sc(id, kicker, title, v, say, src="", **kw):
    d = {"id": id, "kicker": kicker, "title": title, "v": v, "src": src, "say": " ".join(say.split())}; d.update(kw); S.append(d)

ch("n0", "A fresh start is real")
sc("n0s1", "New Year's Eve", "The year ahead is ours",
   {"t": "title", "h": "The Year Ahead Is Ours", "sub": "Motivation, self-reflection, and the individual patient"},
   """Good evening, and happy New Year's Eve. In a few hours, a number on the calendar changes, and nothing about your lab results, your waiting time, or your insurance
   will be any different at one minute past midnight than it was at one minute before. And yet almost everyone feels it: a door opening, a page turning.
   Tonight I want to show you that this feeling isn't foolish. It has been measured, and it can be used. We'll talk about why one patient is never the average
   that the system's report cards describe. We'll talk about how to look back on a hard year in a way that helps rather than hurts.
   And we'll build, together, a plan for the year ahead that's grounded in some of the best-tested ideas in practical psychology.""")
sc("n0s2", "The evidence", "The fresh start effect",
   {"t": "checklist", "items": ["Searches for “diet” rise after new beginnings", "Gym visits rise after them", "Commitments to goals rise after them", "Birthdays, Mondays, new months all count", "You can create your own landmarks"]},
   """In 2014, three researchers at the Wharton School published a study in the journal Management Science called The Fresh Start Effect.
   They looked at Google searches for the word diet, at gym attendance, and at people signing commitment contracts to pursue goals.
   All three rose right after what they called temporal landmarks: the start of a new year, but also a new month, a new week, a birthday, a holiday, a new semester.
   Their explanation is that these landmarks help us draw a line between an old self, with its failures, and a new self who gets to try again.
   That's not self-deception. It's a real lever. And you don't have to wait for January to pull it. Any meaningful date can become a landmark you choose.""",
   src="Dai H, Milkman KL, Riis J. The Fresh Start Effect. Management Science, 2014")
sc("n0s3", "Tonight's promise", "What you'll leave with",
   {"t": "flow", "steps": ["See past the average", "Reflect without blame", "Turn goals into if-then plans", "Build your 2027 page"], "hi": -1},
   """Here's what you'll leave with. First, a clear understanding of why averages describe systems, not people, and why that's good news for you.
   Second, a way to look back on this year that's honest without being cruel. Third, a specific planning tool, tested in dozens of studies, that measurably improves
   how often people follow through on the things they care about. And fourth, a single page for the year ahead that fits on your refrigerator door.
   Grab something to write with if you can. Or just listen. Either way, by the end of this hour, the year ahead will feel a little more like yours.""")
flush()

ch("n1", "You are not the average")
sc("n1s1", "A story from 1952", "The pilot who didn't exist",
   {"t": "stat", "n": 0, "suf": "", "cap": "Air Force pilots, out of more than 4,000 measured, who were average on all ten body dimensions studied"},
   """In the early 1950s, the United States Air Force had a problem. Planes were getting faster and more complex, and too many pilots were struggling to control them.
   The cockpits had been designed around the measurements of an average pilot. So a young researcher named Gilbert Daniels went back to the data from the Air Force's
   1950 survey of more than four thousand flying personnel. He took ten body dimensions that mattered for cockpit design and asked a simple question:
   how many of these pilots are actually average on all ten? The answer was zero. Not one. A cockpit designed for the average pilot fit nobody.
   The lesson designers drew over time wasn't to find better pilots. It was to make seats and controls adjustable, to fit the individual.""",
   src="Daniels GS, The “Average Man”?, Wright Air Development Center Technical Note, December 1952")
sc("n1s2", "A story from 1982", "The median isn't the message",
   {"t": "quote", "q": "The median isn't the message.", "by": "Stephen Jay Gould, Discover magazine, 1985"},
   """Thirty years later, the Harvard scientist Stephen Jay Gould was diagnosed with abdominal mesothelioma, a rare cancer.
   He went to the medical library and read that the median survival after discovery was eight months. He wrote that he sat stunned for about fifteen minutes.
   Then his training kicked in. A median means half of people live longer, and he understood that this kind of survival curve was strongly right-skewed,
   with a long tail stretching out for years. He asked himself where in that curve he was likely to be, given his age, his treatment, and his circumstances.
   His answer was: probably in the long tail. He lived about twenty more years, and wrote one of the most humane essays ever written about medicine and statistics.
   He called it The Median Isn't the Message.""",
   src="Gould SJ, The Median Isn't the Message, Discover, June 1985; reprinted in AMA Journal of Ethics, 2013")
sc("n1s3", "What that means for you", "Averages describe systems, not you",
   {"t": "split", "l": {"h": "What an average tells you", "items": ["How a group did, on the whole", "How a program performs overall", "Where to start asking questions"]},
    "r": {"h": "What it can't tell you", "items": ["Where you fall in the spread", "What your own choices change", "What happens to you specifically"]}},
   """Put those two stories together and you get something every patient deserves to hear. An average, or a median wait, or a one-year survival rate,
   describes how a group of people did. It's useful. It tells you how a program performs overall, and it tells you where to start asking questions.
   But it can't tell you where you'll fall in the spread, or what your own choices will change. The median wait for a kidney in your area may be years.
   But people who get a living donor, who list at a second program, who keep their workup current, who answer the phone at night,
   are not distributed the same way as everyone else. You are not a dot on someone else's average. You're the individual the seat has to adjust to.""")
sc("n1s3b", "Find your place in the spread", "Questions that locate you",
   {"t": "checklist", "items": ["What is the wait for people with my blood type here?", "Would a living donor or paired exchange change my path?", "Would listing at a second program change it?", "What would make my odds better this year?", "What am I doing that's already helping?"]},
   """Gould didn't stop at the median. He asked where he was likely to fall in the spread. You can ask the same kind of questions about your own path.
   What's the typical wait for people with my blood type at this program, and at the next one over? Would a living donor or paired exchange change my path?
   Would listing at a second program change it? What, specifically, would improve my chances this year, and what am I already doing that helps?
   These questions don't ask your team for predictions they can't make. They ask for the factors that move people from the middle of the curve toward the better end.
   Write the answers down. They become the raw material for your 2027 plan.""")
sc("n1s4", "Checkpoint", "Test yourself",
   {"t": "title", "h": "Checkpoint", "sub": "The average pilot"},
   """Quick checkpoint.""",
   q={"p": "Of more than 4,000 Air Force pilots measured on ten body dimensions, how many were average on all ten?",
      "o": ["About half", "About one in ten", "None of them", "Nearly all of them"], "a": 2,
      "why": "Gilbert Daniels found that none of the pilots were average on all ten dimensions. A cockpit built for the average fit nobody, which led to adjustable designs."})
flush()

ch("n2", "Inside a system that measures averages")
sc("n2s1", "How programs are graded", "Report cards built on groups",
   {"t": "checklist", "items": ["Program-specific reports at srtr.org", "Graft survival rates in Medicare's IOTA model", "Risk adjustment to compare programs fairly", "Five-tier ratings for procurement organizations"]},
   """Here's where averages meet your life directly. Transplant programs and procurement organizations are graded constantly, and almost every grade is an average across groups.
   The Scientific Registry of Transplant Recipients publishes program-specific reports. Medicare's IOTA model, updated this year, scores participating kidney hospitals
   in part on a composite graft survival rate, now adjusted for risk using a framework adapted from the registry. Procurement organizations are graded in tiers.
   These measurements matter. They've pushed poor performers to improve, and in some cases out of business. But every one of them looks at the system from above,
   in aggregates. None of them sees the individual patient in front of the clinic desk on a Tuesday morning.""",
   src="CMS IOTA PY2 final rule quick reference, 2026; SRTR program-specific reports")
sc("n2s2", "The trap", "When the grade starts making decisions",
   {"t": "split", "l": {"h": "What a metric is for", "items": ["Spotting programs that need help", "Comparing performance fairly", "Protecting patients from harm"]},
    "r": {"h": "What can go wrong", "items": ["Avoiding patients who might hurt the numbers", "Declining organs that look risky on paper", "Treating people as risk scores"]}},
   """And here's the trap, which has its own session in this series. When a program's survival depends on its average outcomes, the safest move for the program
   isn't always the best move for the patient. A program can protect its numbers by being cautious about which patients it lists, which organs it accepts,
   and whose risks it takes on. That doesn't mean anyone is acting in bad faith. It means a measurement built to protect patients can, at the edges, push people out.
   Risk adjustment exists precisely to soften that pressure, and it helps. But the cleanest protection is the one we've talked about all year:
   an informed, persistent individual who asks to be seen as a person, not as a probability.""")
sc("n2s3", "Your counterweight", "Make yourself legible as a person",
   {"t": "checklist", "items": ["Bring a one-page summary of who you are and what you want", "State your goals: work, family, the life after", "Name your supports: who drives, who stays", "Ask how the program decides, in writing", "Ask what would change their answer"]},
   """So how do you push back against being reduced to a risk score? Make yourself legible as a person. Bring a one-page summary to appointments:
   your conditions, your medications, but also your goals. The job you want to return to. The grandchild you want to see graduate. The life you're working toward after.
   Name your supports, specifically: who drives you, who stays with you after surgery, who handles the pharmacy. Programs worry about what they can't see,
   so show them. And when a decision goes against you, ask how it was made, in writing, and ask what would change the answer.
   The system measures groups. Your job, and ours, is to make sure the person inside the group never disappears.""")
sc("n2s4", "Your own report card", "Data about you, kept by you",
   {"t": "checklist", "items": ["Your key lab numbers and their trend", "Your listing status and the date it began", "Your waiting-time start date", "Every letter you sent, and every answer", "Wins: things that went right"]},
   """If the system keeps report cards on programs, you can keep one on your own journey. Not to grade yourself, but to see clearly.
   A simple log, in a notebook or your phone, with your key lab numbers and how they're trending, your listing status and the date it began,
   the date your waiting time started, every letter you sent and every answer you got. And one more column most people forget: wins.
   The call that got returned. The test you finally got scheduled. When you sit down for your quarterly review, that log turns vague worry into a picture you can act on.
   And when you walk into an appointment carrying it, you're no longer a data point in someone else's spreadsheet. You're the person who brought their own.""")
sc("n2p1", "Live pulse", "Quick pulse",
   {"t": "title", "h": "Live pulse", "sub": "Your answer goes to the Foundation"},
   """A quick pulse, and it shapes what this foundation focuses on in 2027. In the past year, did you ever feel treated more like a number than a person by the system?""",
   poll={"p": "In the past year, did you ever feel treated more like a number than a person?",
         "o": ["Often", "Sometimes", "Rarely", "I'm a professional, and I've seen it happen"]})
flush()

ch("n3", "Looking back without blame")
sc("n3s1", "Three questions", "A review that helps",
   {"t": "checklist", "items": ["What worked, even partly?", "What got in the way, and was it in my control?", "What did I learn about my body, my team, or the system?"]},
   """Now let's look back at 2026. Many people review a year by listing every failure, and that kind of review mostly teaches discouragement.
   Here's a better one, borrowed from how good teams review a project. Three questions. First: what worked, even partly? The phone call that got an answer.
   The appointment you made it to. The week your numbers held. Second: what got in the way, and was it actually in your control? Be honest in both directions.
   Some obstacles were yours to move. Many were not. And third: what did you learn, about your body, your care team, or how the system really works?
   That third question is the one that compounds. Every lesson from this year becomes a shortcut next year.""")
sc("n3s2", "In or out of your control", "Sort the year into two piles",
   {"t": "split", "l": {"h": "Not in my control", "items": ["When an offer arrives", "A program's policies", "An insurer's backlog", "How my disease progressed"]},
    "r": {"h": "In my control", "items": ["Whether I asked in writing", "Whether my contact information was current", "Whether I followed up", "How I spoke to myself"]}},
   """Here's an exercise that's surprisingly freeing. Take the hard things from this year and sort them into two piles. Not in my control:
   when an offer arrived or didn't, a program's internal policies, an insurer's backlog, the way your disease progressed despite your best efforts.
   In my control: whether you asked in writing, whether the program could reach you, whether you followed up after thirty days, and how you spoke to yourself on the bad days.
   You'll probably find the first pile is bigger. That's the truth of living inside a large system. Let that pile go tonight; it was never yours to carry.
   Then look at the second pile. That's where 2027 gets built.""")
sc("n3s2b", "The other list", "What you're proud of",
   {"t": "checklist", "items": ["A conversation you finally had", "A form you finally finished", "A day you showed up anyway", "Someone you helped without being asked", "Something you learned to say"]},
   """Before we move forward, make one more list, and make it on purpose, because it rarely gets written: what you're proud of from this year.
   Not outcomes you were handed. Things you did. A hard conversation you finally had with a doctor, a sibling, or a boss. A form you finally finished.
   A day you showed up anyway, when every part of you wanted to stay in bed. Someone you helped without being asked. A sentence you learned to say,
   like, can you confirm that in writing? Read that list back to yourself. That's the evidence that you can do hard things,
   and it's the best predictor we have of what you'll do next year.""")
sc("n3s3", "Talk to yourself like a coach", "Self-talk that keeps you going",
   {"t": "split", "l": {"h": "Instead of", "items": ["“I always mess this up.”", "“Nothing I do matters.”", "“I should be further along.”"]},
    "r": {"h": "Try", "items": ["“That didn't work. What's one thing to change?”", "“What's the next step I control?”", "“I'm further than I was in January.”"]}},
   """One more thing about looking back: the voice you use matters. People living with long illnesses often develop a harsh inner critic,
   because so much feels out of control, and blaming yourself can feel like a kind of control. But harsh self-talk doesn't produce better follow-through.
   It mostly produces avoidance. So try speaking to yourself the way a good coach speaks to a player who just missed a shot. Not, I always mess this up,
   but, that didn't work, what's one thing to change? Not, nothing I do matters, but, what's the next step I control? Not, I should be further along,
   but, I'm further than I was in January. That's not empty positivity. It's the tone that keeps people trying.""")
flush()

ch("n4", "Motivation that lasts")
sc("n4s1", "The gap", "Good intentions, half the time",
   {"t": "dots", "total": 100, "hi": 53, "hiLabel": "intentions acted on", "loLabel": "intentions not acted on",
    "cap": "In studies of health behaviors, people acted on their good intentions only about half the time"},
   """Here's a humbling fact. When researchers reviewed studies of health behaviors, things like exercise and screening, they found that people
   translated their good intentions into action only about fifty-three percent of the time. Half the time, a sincere intention doesn't become a behavior.
   That's not a character flaw. It's the human condition. Tired people forget. Busy days crowd things out. Fear makes us postpone.
   So if your plan for 2027 is simply to try harder, the research says you'll follow through about half the time. The good news is that
   there's a simple, well-tested way to close a big part of that gap.""",
   src="Sheeran P, 2002, as summarized by the National Cancer Institute, Implementation Intentions")
sc("n4s2", "The tool", "If-then plans",
   {"t": "stat", "n": 94, "suf": "", "cap": "independent tests in a 2006 meta-analysis showing if-then plans improve goal attainment, with a medium-to-large effect"},
   """The tool is called an implementation intention, and it's nothing fancier than an if-then plan. Instead of saying, I'll follow up with my program,
   you say: if it's the first Monday of the month, then I'll send my status message right after breakfast. You link a specific situation to a specific action.
   In 2006, psychologists Peter Gollwitzer and Paschal Sheeran pulled together ninety-four independent tests involving more than eight thousand people.
   If-then plans had a medium-to-large positive effect on reaching goals. Why does it work? Because the decision gets made once, in advance, when you're calm.
   When the moment arrives, you don't have to summon motivation. The situation itself becomes the cue.""",
   src="Gollwitzer PM, Sheeran P, Advances in Experimental Social Psychology, 2006")
sc("n4s3", "Examples", "If-then plans for patients",
   {"t": "checklist", "items": ["If it's the first Monday of a quarter, then I send my status letter", "If a lab result posts, then I write the number in my log that day", "If I'm told “we'll call you,” then I ask “by what date?”", "If a letter arrives from my insurer, then I open it within 24 hours", "If I feel overwhelmed, then I text one person before deciding anything"]},
   """Let's make some together. If it's the first business Monday of January, April, July, or October, then I send my status letter to my program.
   If a new lab result posts to my portal, then I write the number in my log that same day. If someone tells me, we'll call you, then I ask, by what date?
   If a letter arrives from my insurance company, then I open it within twenty-four hours, even if I don't act on it yet. And one for hard days:
   if I feel overwhelmed, then I text one person before I decide anything. Notice that none of these require extra willpower. They require one decision, tonight,
   that saves you dozens of decisions later.""",
   tip={"h": "Write three if-then plans", "t": "Pick three: If it's the first Monday of a quarter, then I send my status letter. If a lab result posts, then I log it that day. If I'm told “we'll call you,” then I ask “by what date?”"})
sc("n4s3b", "Plan for the obstacle", "If this goes wrong, then I'll...",
   {"t": "split", "l": {"h": "The likely obstacle", "items": ["Nobody answers my letter", "I'm too tired on the planned day", "Bad news knocks me flat", "The holidays break my routine"]},
    "r": {"h": "The plan", "items": ["Then I resend it after 14 days, and copy the administrator", "Then I do the two-minute version", "Then I wait one day, then do one small step", "Then I restart on the next Monday"]}},
   """If-then plans get even stronger when you aim them at the obstacles you already know are coming. Researchers have found they help most
   when something tends to get in the way of acting on a goal. So think about what derailed you this year, and plan for it.
   If nobody answers my letter, then I resend it after fourteen days and copy the program administrator. If I'm too tired on the planned day,
   then I do the two-minute version, like sending a single sentence instead of the full letter. If bad news knocks me flat, then I give myself one day,
   and the next day I do one small step. If the holidays break my routine, then I restart on the next Monday, no guilt. Obstacles are predictable. So are your answers.""",
   src="National Cancer Institute, Implementation Intentions construct summary")
sc("n4s3c", "The February slump", "When the fresh start fades",
   {"t": "flow", "steps": ["New Year energy", "February slump", "A new landmark", "Energy returns"], "hi": 1},
   """Let's be realistic about one more thing. The surge of motivation you feel tonight will fade. For most people it fades by February,
   when the days are short, the bills from the holidays arrive, and the new year doesn't feel new anymore. That's normal, and it's exactly why the fresh start research matters.
   It found that motivation rises after many kinds of landmarks, not just January first: a new month, a birthday, even a Monday.
   So when the slump comes, don't conclude that you've failed. Find the next landmark, mark it, and begin again. Your if-then plans will keep running
   through the slump, because they don't depend on how you feel. That's the whole point of them.""",
   src="Dai H, Milkman KL, Riis J. Management Science, 2014")
sc("n4s4", "For care partners", "Plans for two",
   {"t": "checklist", "items": ["If an appointment is booked, then we both put it in our calendars", "If a call goes badly, then we debrief within a day", "If I'm running on empty, then I ask for a specific kind of help", "If it's Sunday evening, then we look at the week together"]},
   """Care partners, if-then plans work beautifully for two. If an appointment gets booked, then it goes into both of your calendars immediately,
   so nothing lives in only one head. If a phone call with the program goes badly, then you debrief together within a day, before resentment hardens.
   If you're running on empty, then you ask someone for a specific kind of help, like can you drive on Thursday, rather than a vague, let me know if you need anything.
   And if it's Sunday evening, then you sit down for ten minutes and look at the week ahead together. Caregiving fails most often not from lack of love,
   but from too many decisions made by one exhausted person. Plans spread the load.""")
sc("n4s5", "Checkpoint", "Test yourself",
   {"t": "title", "h": "Checkpoint", "sub": "If-then plans"},
   """Let's check that idea.""",
   q={"p": "Which of these is an implementation intention, or if-then plan?",
      "o": ["“I'll be more organized next year.”", "“If it's the first Monday of the month, then I'll send my status message after breakfast.”", "“I really want to stay on top of things.”", "“I'll try harder with my follow-ups.”"],
      "a": 1, "why": "An if-then plan links a specific situation to a specific action, so the decision is made in advance. Across 94 tests, these plans improved goal attainment with a medium-to-large effect."})
flush()

ch("n5", "Your page for 2027")
sc("n5s1", "One page", "The 2027 page",
   {"t": "checklist", "items": ["One thing I want most this year", "Three if-then plans", "Four status-letter dates", "Two people on my team, and their roles", "One reward for effort, not outcome"]},
   """Let's build your page for 2027. One sheet, on the refrigerator or in your phone. At the top: the one thing you want most this year.
   Not ten things. One. Maybe it's getting active on the list. Maybe it's finding a living donor. Maybe it's simply feeling stronger by summer.
   Below that, your three if-then plans. Then four dates for your quarterly status letters, early in January, April, July, and October.
   Then two people on your team and their specific roles: who drives, who reviews letters, who you call on bad days. And at the bottom, one reward you'll give yourself
   for effort, regardless of outcome. That's it. A page that small actually gets used.""",
   tip={"h": "Build your 2027 page", "t": "One goal; three if-then plans; status letters on Jan 4, Apr 5, Jul 6 and Oct 4; two named helpers and their roles; one reward for effort."})
sc("n5s2", "The quarterly rhythm", "Four landmarks you create",
   {"t": "timeline", "ev": [["Jan 4", "Status letter, update your log, set Q1 if-then plans"], ["Apr 5", "Status letter, review acceptance criteria"], ["Jul 6", "Status letter, midyear review with your care partner"], ["Oct 4", "Status letter, check coverage for the coming year"]]},
   """Remember the fresh start effect? You don't have to wait a whole year for the next one. Create four landmarks. Early in each quarter.
   January fourth: send your status letter, update your log, and set your first if-then plans. April fifth: status letter again, and ask to review your acceptance criteria.
   July sixth, because the fifth is the holiday: status letter, plus a midyear review with your care partner. October fourth: status letter, and check your coverage for the coming year
   before open enrollment decisions arrive. Four fresh starts, built into your calendar, each one a chance to begin again without waiting for another New Year's Eve.""")
sc("n5s2b", "Your roster", "Name the team",
   {"t": "checklist", "items": ["Driver: who gets you there", "Reader: who reviews letters and forms", "Caller: who makes calls when you can't", "Listener: who you call on bad days", "Backup: who has a key and your list of medicines"]},
   """No one gets through this alone, so put names on your team. Not a vague network of people who said let me know. Specific roles.
   A driver who gets you to appointments. A reader who reviews letters and forms with you before you send them. A caller who can make phone calls for you
   when you're too sick, with a signed release on file so the program will talk to them. A listener, the person you call on bad days who doesn't try to fix it.
   And a backup, someone with a key to your home and a copy of your medication list. People are often relieved to be given a specific job.
   Asking for a role is easier than asking for help, and it's far more likely to get a yes.""")
sc("n5s3", "Hope, grounded", "Why the outlook is real",
   {"t": "split", "l": {"h": "What changed in 2026", "items": ["Status-change notices at IOTA hospitals", "Procurement organizations held to grades", "More of the system visible to the public"]},
    "r": {"h": "What you bring to 2027", "items": ["Knowing how to ask in writing", "If-then plans that run on their own", "A team, and a foundation behind you"]}},
   """I promised a positive outlook, and I want it to be an honest one. The system didn't transform this year. But it moved. Medicare patients at hospitals in the IOTA model
   now must be told when they're made ineligible for offers. Procurement organizations are now graded, and the worst can lose their territories.
   More of what used to happen behind closed doors is now on the public record, partly because patients and families kept asking.
   And you bring something into 2027 you may not have had a year ago: knowing how to ask in writing, a planning tool that keeps working when motivation fades,
   and a community. That's not wishful thinking. That's leverage.""",
   src="CMS IOTA PY2 final rule, 2026")
sc("n5s4", "Purpose", "Helping someone else",
   {"t": "checklist", "items": ["Share what you've learned with one newer patient", "Bring a friend to a session", "Tell your story when you're ready", "Volunteer an hour a month with the Foundation"]},
   """One of the most reliable sources of motivation isn't about you at all. It's helping someone else. You know things this year that you didn't know a year ago:
   how to ask for your status, what a reason code is, how the waiting time rules work, how to survive an insurance call.
   Somewhere there's a newly diagnosed patient or a brand-new care partner who would give anything to know what you know. Share it with one of them.
   Bring a friend to one of these sessions. Tell your story, when you're ready, in a way that feels safe. Or volunteer an hour a month with this foundation.
   Purpose doesn't erase hardship. But it turns hard-won knowledge into something that outlives the hard days.""",
   link={"label": "Volunteer with the Foundation", "href": "cif-volunteer-page.html"})
sc("n5p2", "Live pulse", "Quick pulse",
   {"t": "title", "h": "Live pulse", "sub": "Your answer goes to the Foundation"},
   """Last pulse of the year, and it helps us plan 2027. What's the one thing you most want from this year?""",
   poll={"p": "What do you most want from 2027?",
         "o": ["To get active, or stay active, on the list", "To find a living donor", "To feel stronger and steadier", "To help someone else through this"]})
flush()

ch("n6", "Into the new year")
sc("n6s1", "Before midnight", "One minute of quiet",
   {"t": "checklist", "items": ["Breathe in slowly for four counts", "Out for six", "Name one thing from 2026 you're leaving behind", "Name one thing you're carrying into 2027"]},
   """Before we close, let's take one quiet minute together. Breathe in slowly for a count of four. Out for a count of six. Again.
   Now name one thing from 2026 you're leaving behind tonight. A grudge. A fear that turned out not to come true. A habit of saying yes when you meant no.
   And name one thing you're carrying forward into 2027. A relationship that held. A skill you built. A question you've learned to ask.
   You don't have to say them aloud. Just know them. That's your own small landmark, a line between who you were this year and who you're choosing to be next.""")
sc("n6s1b", "A letter to July", "Write to your future self",
   {"t": "checklist", "items": ["What you hope will be true by July", "What you're worried about tonight", "One thing you want to remember", "Seal it, date it: open on July 6"]},
   """Here's one last practice, if you'd like it. Tonight or tomorrow, write a short letter to yourself to open on July sixth, your midyear landmark.
   Write what you hope will be true by then. Write what you're worried about tonight, honestly. And write one thing you want to remember, something you've learned,
   or someone you're grateful for. Seal it and write the date on the envelope. In July, it will show you how much moved, even if not everything did,
   and how many of tonight's worries never arrived. People who look back often discover they were braver than they felt at the time.
   This letter will be your proof.""")
sc("n6s2", "Happy New Year", "Next time: prior authorization",
   {"t": "title", "h": "Next session", "sub": "Tuesday, January 5 · 8 PM Eastern · Prior Authorization: Permission to Stay Alive"},
   """Thank you for ending the year with me. Next Tuesday, January fifth, at eight Eastern, we open 2027 by looking at prior authorization,
   the approvals insurers require for the medications that keep transplant recipients alive, and how to fight a denial in writing.
   Bring your page for 2027, and bring your questions. Use the buttons on your screen to email yourself tonight's plan, send me a question,
   or share this hour with someone who needs a fresh start. The year ahead isn't promised to be easy. But it is ours.
   Happy New Year, from all of us at the Cold Ischemia Foundation.""",
   offer=True, link={"label": "Volunteer with the Foundation", "href": "cif-volunteer-page.html"})
flush()

OUT = {"title": "The Year Ahead Is Ours: Motivation, Self-Reflection, and the Individual Patient",
       "subtitle": "Why you are not the average, how to look back without blame, and a one-page plan for 2027",
       "voice": "am_michael", "date": "2026-12-31",
       "learn": [["The fresh start effect", "Why new beginnings boost follow-through, and how to create your own."],
                 ["You are not the average", "The pilot who didn't exist, and the median that isn't the message."],
                 ["A system of averages", "How report cards shape decisions, and how to stay visible as a person."],
                 ["Looking back without blame", "Three review questions and two piles."],
                 ["If-then plans", "The planning tool tested across 94 studies."],
                 ["Your page for 2027", "One goal, three plans, four status dates."]],
       "chapters": CH,
       "offer": {"enabled": True, "href": "https://payhip.com/b/c3HCL", "kicker": "For your 2027 page",
                 "text": "Track your lab trend, your key dates and your waiting-time file in one place, with ready-to-send letters."}}
if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    d = os.path.join(root, "webinar", "episodes", OUT["date"]); os.makedirs(d, exist_ok=True)
    json.dump(OUT, open(os.path.join(d, "script.json"), "w"), ensure_ascii=False, indent=1)
    print("scenes", sum(len(c["scenes"]) for c in CH), "words", sum(len(s["say"].split()) for c in CH for s in c["scenes"]))
