"""Episode for Thursday, Dec 17, 2026: Parked: The Inactive List Nobody Tells You About."""
import json, os

S = []
def sc(id, kicker, title, v, say, src="", **kw):
    d = {"id": id, "kicker": kicker, "title": title, "v": v, "src": src, "say": " ".join(say.split())}
    d.update(kw); S.append(d)

CH = []
def ch(id, title):
    CH.append({"id": id, "title": title, "scenes": []})
def flush():
    CH[-1]["scenes"].extend(S); S.clear()

# ---------------- e0 ----------------
ch("e0", "The list behind the list")
sc("e0s1", "Tonight", "Four in ten",
   {"t": "stat", "n": 40, "suf": "%+", "cap": "of the kidney waiting list was inactive on every year-end snapshot from 2013 to 2022"},
   """Good evening. Tonight we're going to talk about a part of the waiting list that almost nobody describes out loud.
   When people picture the national kidney waiting list, they picture a line. You join it, you wait, and one day the phone rings.
   But on every year-end snapshot from 2013 through 2022, somewhere between forty and forty-six percent of the people on that list
   were not in the line at all. They were registered. Their names were in the system. Their waiting time was counting.
   And yet they could not receive a single organ offer. The official word for that is inactive. Inside programs, it's sometimes called status seven.
   I call it being parked. And for the next hour, I'm going to show you how people get parked, how long they stay there,
   what it costs them, and the exact written questions that force a program to tell you where you stand.""",
   src="OPTN Transplant Coordinators Committee, Require Patient Notification for Waitlist Status Changes, public comment proposal, 2025")
sc("e0s2", "Definitions first", "Active and inactive",
   {"t": "split", "l": {"h": "Active", "items": ["Registered on the waiting list", "Matched against every donor", "Can receive organ offers"]},
    "r": {"h": "Inactive (status 7)", "items": ["Still registered on the list", "Skipped when donors are matched", "No offers until reactivated"]}},
   """Let's get the definitions right, because the words matter. An active candidate is registered and eligible. When a donor kidney becomes available,
   the computer runs a match, and active candidates can be offered that kidney. An inactive candidate is also registered.
   The program has entered them into the national system. But at that moment, they are ineligible to be considered for organ offers.
   When the match runs, they are passed over. Not ranked lower. Passed over entirely. Inactive status is meant to be temporary.
   It exists for real reasons, like a patient who is recovering from surgery or an infection and couldn't safely have a transplant this week.
   The problem isn't that inactive status exists. The problem is what happens when it becomes quiet, long, and unexplained.""",
   src="OPTN definitions, Require Patient Notification for Waitlist Status Changes, 2025")
sc("e0s3", "In their own words", "May or may not be aware",
   {"t": "quote", "q": "Inactive candidates may or may not be aware of their status, its reasoning, or its impact.",
    "by": "OPTN Transplant Coordinators Committee, public comment proposal, August 2025"},
   """Here's the sentence that made me build this session. It comes from the transplant system's own coordinators committee,
   in a formal proposal released for public comment in August of 2025. They wrote that inactive candidates may or may not be aware of their status,
   its reasoning, or its impact. Read that slowly. The people who run the waiting list, in writing, acknowledged that a patient can be parked
   and not know it. Not know why. And not understand what it's costing them. If you've ever wondered whether you're overreacting
   when you ask your program for your status in writing, you're not. The system itself has admitted the gap. Tonight we close it for you.""",
   src="OPTN TCC public comment proposal, August 13, 2025")
flush()

# ---------------- e1 ----------------
ch("e1", "How the parking lot got built")
sc("e1s1", "A rule change in 2003", "Waiting time without offers",
   {"t": "flow", "steps": ["Before 2003: inactive time didn't count", "Nov 2003 rule change", "Inactive time counts toward waiting", "Programs list earlier, inactive", "The parked list grows"], "hi": 1},
   """To understand the inactive list, you have to go back to November of 2003. Before then, a kidney candidate who was inactive
   generally did not build waiting time. In November 2003, national policy was amended so that kidney candidates could accrue waiting time
   while registered as inactive. On paper, that was a kindness. A patient whose evaluation wasn't finished wouldn't lose months of credit
   because of a scheduling backlog. But incentives move behavior. Once inactive time counted, programs had a reason to register people earlier,
   before their workups were done, and park them as inactive while the paperwork caught up. The list didn't just grow. It changed shape.""",
   src="Grams ME et al., American Journal of Transplantation, 2013")
sc("e1s2", "The shape of the change", "From 2 percent to about 1 in 3",
   {"t": "line", "pts": [[2002, 2.3], [2011, 31.4], [2022, 35]], "suf": "%", "lab": "New adult kidney candidates registered as inactive from day one"},
   """Here's what that looked like. Researchers at Johns Hopkins studied more than two hundred sixty-two thousand first-time adult kidney candidates
   listed between 2000 and 2011. Before the 2003 change, about two point three percent of new candidates were registered as inactive from the start.
   By 2011, it was thirty-one point four percent. Nearly one in three people walked onto the list already parked. And it didn't reverse.
   The Scientific Registry of Transplant Recipients looked at almost one hundred eighty-nine thousand adult kidney candidates from 2021 through 2023
   and found that thirty-five percent were inactive on the very day they were listed. So when someone tells you, congratulations, you're on the list,
   your very next question should be: active or inactive?""",
   src="Grams ME et al., AJT 2013 (2000–2011 cohort); SRTR, Lyden et al., World Transplant Congress 2025 poster (2021–2023 cohort)")
sc("e1s3", "Who got parked", "Not everyone equally",
   {"t": "checklist", "items": ["Older candidates", "Women", "Black candidates", "Candidates with higher body mass index"]},
   """The same Johns Hopkins study looked at who was being registered as inactive from the start, and it wasn't random.
   Candidates first listed as inactive were more often older, more often female, more often African American,
   and more likely to have a higher body mass index. Hold onto that pattern, because we'll see it again later tonight
   when we look at who gets reactivated quickly and who doesn't. A status that was supposed to be a neutral holding area
   turned out to land harder on some groups than others. That's not an accusation against any single program.
   It's what the national data shows, and it's why a patient in any of those groups should be especially careful to confirm their status in writing.""",
   src="Grams ME et al., American Journal of Transplantation, 2013")
sc("e1s4", "Checkpoint", "Test yourself",
   {"t": "title", "h": "Checkpoint", "sub": "What changed in 2003?"},
   """Let's lock that in with a quick checkpoint.""",
   q={"p": "What did the November 2003 national policy change allow?",
      "o": ["Inactive kidney candidates to receive offers", "Kidney candidates to build waiting time while inactive", "Programs to remove inactive candidates automatically", "Patients to see their status online"],
      "a": 1, "why": "Since November 2003, kidney candidates accrue waiting time while inactive. That protected patients from losing credit, but it also made registering people early and parking them much more common."})
flush()

# ---------------- e2 ----------------
ch("e2", "Why people get parked")
sc("e2s1", "The official reasons", "What the codes say",
   {"t": "bars", "items": [["Workup incomplete", 68.2], ["Insurance issues", 8.7], ["Too sick", 6.8], ["Too well", 5.5], ["Weight", 3.3], ["Living donor only", 2.5], ["Candidate choice", 2.4]], "suf": "%",
    "cap": "Reasons recorded for new adult kidney candidates listed inactive, 2016"},
   """Every time a program makes someone inactive, it has to pick a reason code. The national annual data report publishes those reasons.
   Look at 2016, for new adult kidney candidates listed as inactive. More than two out of three, sixty-eight point two percent,
   were coded as candidate workup incomplete. Insurance issues were next at about nine percent. Too sick, about seven. Then a strange one:
   too well, five and a half percent. That usually means the person's kidneys aren't failing badly enough yet to need a transplant right now.
   Weight, living donor only, candidate choice. Notice what dominates. It isn't danger. It's unfinished paperwork, tests, and appointments.
   In other words, the most common reason someone is parked is something that can usually be fixed, if somebody owns fixing it.""",
   src="OPTN/SRTR 2017 Annual Data Report: Kidney, Table KI 1")
sc("e2s2", "Still true today", "Unfinished work, 2021 to 2023",
   {"t": "pair", "a": {"n": 71, "of": 100, "lab": "Listed inactive because the workup was incomplete"}, "b": {"n": 43, "of": 100, "lab": "Of all later inactivations, for an incomplete workup"},
    "cap": "Adult kidney candidates, 2021–2023, Scientific Registry of Transplant Recipients"},
   """Has it changed? Not much. In the registry's 2021 to 2023 analysis, an incomplete workup was the reason for seventy-one percent of people listed as inactive
   on day one. And among people who were made inactive at any point later, forty-three percent were inactivated for an incomplete workup,
   and twenty-seven percent because they were temporarily too sick. So here's what that means for you. If you're inactive, there's a strong chance
   the thing standing between you and offers is a list of tests, consults, or documents. A cardiac stress test. A dental clearance. A cancer screening.
   An insurance approval. Each one is a task with an owner and a date. Your job is to make sure every one of those tasks has both.""",
   src="SRTR, Lyden et al., Dynamics of inactive status use in adult kidney candidates, WTC 2025 poster")
sc("e2s3", "Two kinds of parking", "Medical pause or paperwork pause",
   {"t": "split", "l": {"h": "A medical pause", "items": ["Recovering from surgery or infection", "Too sick to operate this month", "Has a clear end point"]},
    "r": {"h": "A paperwork pause", "items": ["Test not scheduled or expired", "Insurance approval pending", "Can drift for months"]}},
   """It helps to sort inactive status into two kinds. The first is a medical pause. You're in the hospital with pneumonia, or you just had a procedure,
   and nobody should be operating on you this month. That kind of pause is protective, and it usually has a natural end point.
   The second kind is a paperwork pause. A test was never scheduled. A result expired. A consult note never got faxed. An insurance approval is sitting in a queue.
   That kind of pause doesn't end on its own. It ends when someone acts. And when nobody tells the patient, nobody acts.
   So when you learn you're inactive, the first thing to find out is which kind of pause you're in. The questions are different, and so is the urgency.""")
sc("e2s3b", "Behind the codes", "Too sick, too well, and insurance",
   {"t": "split", "l": {"h": "Too sick or too well", "items": ["Too sick: a time-limited medical pause", "Too well: kidney function not low enough yet", "Both should have a review date"]},
    "r": {"h": "Insurance issues", "items": ["An approval or coverage gap", "Usually owned by a financial coordinator", "Ask for the exact document missing"]}},
   """Let's look closer at three of those codes, because each one points to a different person you need to talk to.
   Too sick means a doctor has decided that, right now, surgery would be unsafe. That's a medical judgment, and it should come with a plan to re-check.
   Ask: when will you look at this again, and what would need to improve? Too well usually means your kidney function hasn't fallen far enough
   for transplant to be the next step yet, and you're registered early to build time. Ask what number or event would change that.
   And insurance issues almost always belong to a financial coordinator, not the nurse who calls you about tests.
   Ask that coordinator one precise question: what exact document or approval is missing, and who is waiting on whom?
   Insurance problems can sit for months simply because the patient doesn't know which office holds the file.""",
   src="OPTN/SRTR 2017 Annual Data Report: Kidney, Table KI 1")
sc("e2s4", "Your first move", "Ask for the code",
   {"t": "checklist", "items": ["What reason code is entered for me?", "What date did it start?", "What exactly would make me active?", "Who owns each step, and by when?"]},
   """Here's your first move, and it costs nothing. Ask your transplant coordinator four questions. What reason code is entered for me in the national system?
   On what date did my inactive status start? What, exactly, needs to happen for me to become active? And who owns each of those steps, and by what date?
   Notice the wording. Not, am I okay? Not, is everything fine? Those questions invite a reassuring answer. These questions ask for facts that already exist in the record.
   A program must choose a reason when it inactivates someone. The date is in the system. The steps are known. You're simply asking to see what's already there.""",
   tip={"h": "Ask for your inactive reason code", "t": "Ask your coordinator, in writing: what reason code is entered for me, what date did it start, what exactly would make me active, and who owns each step by what date?"})
flush()

# ---------------- e3 ----------------
ch("e3", "What being parked costs")
sc("e3s1", "The survival gap", "About twice the risk",
   {"t": "stat", "n": 2.21, "dec": 2, "suf": "×", "cap": "adjusted risk of dying on the waiting list for candidates listed inactive, compared with active candidates"},
   """Now let's talk about why this isn't a small administrative detail. In the Johns Hopkins study, being registered as inactive was associated with
   a substantially higher risk of dying while on the waiting list. After adjusting for other factors, the hazard was two point two one times higher.
   And inactive candidates had a lower chance of ever receiving a transplant. Their adjusted likelihood of eventual transplant was about thirty-two percent lower.
   Now, I want to be careful. Some of that gap exists because inactive patients are sicker to begin with. A study like this shows a strong association,
   not proof that the status itself caused every death. But here's the point that matters for you. Time spent parked is time without offers,
   and for people living with kidney failure, time is the one resource nobody can give back.""",
   src="Grams ME et al., AJT 2013: aHR 2.21 for waitlist mortality; aRR 0.68 for eventual transplant")
sc("e3s2", "How long people stay", "One in three still parked a year later",
   {"t": "dots", "total": 100, "hi": 35, "hiLabel": "not reactivated within a year", "loLabel": "reactivated within a year",
    "cap": "Of every 100 kidney candidates made inactive"},
   """So how long does a pause last? The registry presented this to the national Patient Affairs Committee in December 2024.
   In both of the periods they studied, 2017 through 2019 and 2021 through 2023, about sixty-two to sixty-five percent of inactive candidates
   were reactivated within one year. Flip that around. Roughly one out of every three people who are made inactive is still not active a year later,
   or has left the list. A year. For someone who is already sick, already on a demanding treatment schedule, a year of no offers is enormous.
   This is why the very next thing I'm going to show you, the way the waiting time rules work, is both good news and a trap.""",
   src="OPTN Patient Affairs Committee meeting summary, December 4, 2024 (SRTR presentation)")
sc("e3s3", "Unequal exits", "Who gets back in faster",
   {"t": "split", "l": {"h": "More often inactivated", "items": ["Candidates on Medicaid", "Wide differences by region", "Varies from program to program"]},
    "r": {"h": "Slower to be reactivated", "items": ["Black candidates spend longer inactive", "White candidates reactivated faster in prior research", "Gaps remain after allocation reforms"]}},
   """Here's the pattern I asked you to hold onto. The registry's newest analysis found that the use of inactive status varies by social factors,
   with Medicaid patients more often inactive than privately insured patients, and with wide differences from region to region.
   Black candidates spent longer in inactive status. Earlier research had already found that white kidney candidates were reactivated more quickly
   after inactivation than Black and Hispanic candidates. A Yale team writing in JAMA Surgery in 2019 found that racial disparities in access persisted
   once inactive status was taken into account, even after the 2014 kidney allocation reforms. The registry's own authors recommended
   simpler communication about waitlist status, better reporting, and more consistent practices across programs. In plain words: tell patients.""",
   src="SRTR, Lyden et al., WTC 2025 poster; Kulkarni S et al., JAMA Surgery, 2019")
sc("e3s4", "Don't stop the other road", "Inactive doesn't stop living donation",
   {"t": "split", "l": {"h": "Deceased-donor list", "items": ["Paused while inactive", "Waiting time still builds (kidney)", "Offers resume after reactivation"]},
    "r": {"h": "Living-donor path", "items": ["Can keep moving in parallel", "Donor evaluated by their own team", "Ask about paired exchange"]}},
   """Here's something that gets lost when people hear the word inactive. Being parked on the deceased-donor list doesn't have to freeze everything.
   If someone in your life is willing to be evaluated as a living donor, that process runs on its own track, with the donor's own evaluation team.
   Your program may still need your workup finished before surgery, but the donor's testing can often move forward at the same time.
   One of the reason codes you saw earlier was living donor only, which shows programs do register people specifically on that path.
   And if a willing donor isn't a match for you, ask about paired exchange, where two or more incompatible pairs swap donors.
   The point is simple: an inactive status is a reason to push harder on every road you have, not a reason to wait on one.""",
   src="OPTN/SRTR 2017 Annual Data Report: Kidney, Table KI 1")
sc("e3p1", "Live pulse", "Quick pulse",
   {"t": "title", "h": "Live pulse", "sub": "Your answer goes to the Foundation"},
   """Let me ask you directly, and your answer goes to the Foundation, so it helps us decide what to fight for next.
   Right now, tonight, do you know for certain whether you or the person you care for is active on the list?""",
   poll={"p": "Do you know for certain, tonight, whether you or your loved one is active on the list?",
         "o": ["Yes, I have it in writing", "I think so, but nothing in writing", "No, I don't know", "I'm not on a list, or I'm a professional"]})
flush()

# ---------------- e4 ----------------
ch("e4", "Waiting time: good news with a catch")
sc("e4s1", "The good news", "Your clock keeps running",
   {"t": "clock", "hours": 24, "cap": "For kidney candidates, waiting time keeps building while inactive. Offers do not."},
   """Here's the good news. For kidney candidates, waiting time continues to build while you're inactive. The 2025 coordinators committee proposal
   confirms it, and notes that heart and liver candidates don't get the same treatment. So if you've been inactive for eight months,
   you haven't lost those eight months of credit. In fact, your ranking may quietly be getting better. Now here's the catch.
   Waiting time without offers is like money in an account you can't open. It only helps the day you're reactivated. And every day you're parked
   is a day someone with less time than you can still be offered a kidney you might have matched. So the goal isn't to protect your waiting time.
   For kidneys, that happens automatically. The goal is to be active, so that the time you've built can actually be used.""",
   src="OPTN TCC public comment proposal, 2025; Grams ME et al., AJT 2013")
sc("e4s2", "An uncomfortable question", "Parked on purpose?",
   {"t": "title", "h": "An incentive deserves daylight", "sub": "A concern raised at the national Patient Affairs Committee, March 2023"},
   """There's an uncomfortable question here, and it wasn't raised by me. In March 2023, when the national Patient Affairs Committee discussed
   the volume of inactive kidney candidates, a member suggested that some programs might keep candidates inactive until they've built more waiting time.
   The meeting summary records it as a suggestion, not a finding, and I'm presenting it the same way. But think about why someone would say it.
   If inactive time counts, then registering early and parking costs a program nothing, while getting a patient fully evaluated and active costs staff time.
   That's an incentive. And incentives deserve daylight. Which is exactly why your written status, your reason code, and your timeline matter.""",
   src="OPTN Patient Affairs Committee meeting summary, March 21, 2023")
sc("e4s3", "Know your start date", "When did your clock start?",
   {"t": "checklist", "items": ["The date my waiting time started", "What that date was based on", "Whether any credit has been added since", "My current status and its start date"]},
   """While you're asking, ask one more thing: when did my waiting time start, and what was it based on? For most adult kidney candidates,
   the clock starts at the earlier of two dates: the day you began regular dialysis, or the day you were registered with your kidney function at or below twenty.
   Mistakes happen in records, and patients who never ask never find them. In recent years, thousands of Black kidney candidates received added waiting time
   after the national system stopped using a race-based kidney function formula, and programs were required to review every kidney candidate.
   The lesson is the same: your waiting time is a number in a record, and you have every right to see it and check it.""",
   src="OPTN kidney allocation policy; OPTN eGFR waiting time modification requirements, 2023–2026",
   tip={"h": "Get your clock in writing", "t": "Ask your program: what date does my waiting time start from, what was it based on, and has any credit been added? Keep the answer with your records."})
sc("e4s4", "Be reachable", "The code nobody wants",
   {"t": "checklist", "items": ["Every phone number current with the program", "A backup contact who can reach you", "Phone on and charged at night", "Tell them before you travel", "Confirm your address for letters"]},
   """There's one reason code that should never apply to anyone in this room: candidate could not be contacted. It's rare, but it exists,
   and so does a related problem. When an offer comes, programs often have very little time to reach the patient. If they can't, the kidney may go to the next person.
   So check the basics. Is every phone number the program has for you current? Do they have a backup contact, someone who always knows where you are?
   Is your phone on and charged at night? Do you tell the program before you travel? And is your mailing address correct,
   so the letters we've been talking about actually reach you? These sound small. They're not. An active status only works if the call can find you.""",
   src="OPTN/SRTR 2017 Annual Data Report: Kidney, Table KI 1")
flush()

# ---------------- e5 ----------------
ch("e5", "Active on paper, parked in practice")
sc("e5s1", "A deeper problem", "Listed so no offer can arrive",
   {"t": "stat", "n": 700, "suf": "+", "cap": "active heart registrations found with an acceptable donor age set to 98–99, at 16 programs (2024 investigation)"},
   """Now I want to show you something even quieter than inactive status. In December 2025, the federal agency that oversees the transplant network,
   HRSA, sent a letter to the network's board about what it called potentially ineffective listing. This is when a patient is listed as active,
   but with settings that make an offer almost impossible. The example that triggered it came from heart programs. A 2024 investigation found
   more than seven hundred active heart registrations, at sixteen programs, where the acceptable donor age had been set to ninety-eight or ninety-nine.
   Think about what that does. On paper, active. Waiting time counting. In practice, filtered so tightly that no realistic donor would ever match.""",
   src="HRSA letter to the OPTN Board, ineffective listing parameters, December 18, 2025")
sc("e5s2", "How it happened", "A guidance page left up for years",
   {"t": "timeline", "ev": [["Apr 2020", "COVID-era OPTN communication suggests the extreme setting"], ["Sep 2024", "That page is still online"], ["2024", "Investigation: 700+ active registrations, 16 programs"], ["Sep 2025", "104 registrations at 32 programs still flagged"], ["Dec 2025", "HRSA asks the OPTN for rules and system limits"]]},
   """How did that happen? According to HRSA's letter, five of nine programs that were reviewed pointed to an April 2020 network communication,
   from the early COVID period, that recommended the setting. That page stayed online until at least September 2024. Programs said they listed patients
   this way so they could keep accruing waiting time. HRSA also noted at least one case where it caused harm: two candidates waited longer than they should have,
   because of an auditing gap during a staff absence. As of September 2025, HRSA's preliminary review still flagged one hundred four registrations,
   seventy-four of them active, at thirty-two programs, with donor age, weight, height, or body mass index limits that may not fit receiving offers.""",
   src="HRSA letter to the OPTN Board, December 18, 2025")
sc("e5s3", "Why this matters to you", "Your filters are part of your status",
   {"t": "checklist", "items": ["Donor age range I'll accept", "Donor size limits, if any", "Distance or travel limits", "Kidney quality score range", "Any other screening limits on my record"]},
   """The letter centered on heart listings, but the lesson reaches every organ. Your status isn't just one word, active or inactive.
   It's also the set of filters attached to your record: the donor ages, sizes, distances, and quality ranges your program has told the system you'll accept.
   If those settings are too narrow, you can be active and still effectively parked. So when you ask for your status, ask for your acceptance criteria too.
   And ask the follow-up: do these limits still fit me today? A setting that made sense two years ago, when you were healthier or the program was cautious,
   may be costing you offers now. You won't know unless you see it.""",
   tip={"h": "Ask for your acceptance criteria", "t": "Ask, in writing: what donor age, size, distance and quality limits are set on my record, when were they last reviewed, and do they still fit me today?"})
sc("e5s4", "Checkpoint", "Test yourself",
   {"t": "title", "h": "Checkpoint", "sub": "Active on paper"},
   """Quick checkpoint.""",
   q={"p": "What is “ineffective listing,” as HRSA described it in December 2025?",
      "o": ["Being removed from the list without notice", "Being listed as active with settings that make offers very unlikely", "Being listed at two programs at once", "Being listed before your evaluation starts"],
      "a": 1, "why": "HRSA described patients listed with criteria, like a donor age of 98 to 99, that make offers very unlikely while waiting time keeps building. Your acceptance criteria are part of your real status."})
flush()

ch("e5b", "Behind the scenes: how a status change happens")
sc("e5bs1", "One click", "How you become inactive",
   {"t": "flow", "steps": ["Coordinator opens your record", "Changes status to inactive", "Picks a reason code", "Saves", "Matching skips you from then on"], "hi": 4},
   """So what does it actually look like when someone is made inactive? It's not a hearing. It's not a meeting you're invited to.
   A staff member at your program opens your record in the national waitlist system, changes your status to inactive, picks a reason code, and saves.
   From that moment, when a donor match runs, you're skipped. Early in the pandemic, the network's own answers to programs put it plainly:
   the only requirement for inactivating an individual candidate was to change the status in the system. No additional notice to the network.
   And, in their words when asked whether patient notification was required for an individual inactivation: no.
   Reactivation is the same click in reverse, though it may require new clinical information to justify it.
   That's why a status can change without you ever hearing about it. The system was built to be fast, not to be talkative.""",
   src="UNOS, FAQs on inactivation during COVID-19, March 23, 2020")
sc("e5bs2", "A revealing contrast", "When a whole program goes quiet",
   {"t": "split", "l": {"h": "Your program goes inactive", "items": ["Written notice required", "Reason and expected length", "How you'll be told when it reopens", "Your options to transfer waiting time"]},
    "r": {"h": "Only you go inactive", "items": ["No national notice rule for years", "No required reason letter", "No required timeline", "You find out by asking"]}},
   """Here's a contrast that tells you a lot about how the system thinks. When an entire transplant program becomes inactive,
   because a surgeon leaves or a unit closes temporarily, there have long been national rules requiring the program to notify its patients in writing.
   Those letters must include the reason, the expected length of the inactivity, how patients will be told when it reopens,
   and patients' options, including transferring their accrued waiting time to another transplant hospital.
   Now compare that to what happens when only you are made inactive. For years there was no equivalent national requirement at all.
   The system recognized that a patient deserves to know when the program stops working for them. It took much longer to recognize
   that a patient deserves the same courtesy when the program stops working for just one person.""",
   src="OPTN Bylaws, Appendix D: patient notification for waiting list inactivation; OPTN public comment proposal, 2012")
sc("e5bs3", "Inside the debate", "Not everyone wanted the letter",
   {"t": "bars", "items": [["Strongly support", 1], ["Support", 11], ["Neutral", 1], ["Oppose", 6]], "suf": "",
    "cap": "Sentiment on the 2025 notification proposal at one regional meeting (Region 8)"},
   """You might assume everyone agreed that patients should be told. They didn't. When the national board voted in August 2025 on whether to even release
   the notification proposal for public comment, the vote was twenty-five to approve and six to reject. At one regional meeting that summer,
   six attendees opposed it. The objections were mostly about workload: letters for short inactive periods, letters that cross in the mail with a reactivation,
   staff time, how compliance would be checked. Some suggested phone calls or portal messages instead of letters. Those are real operational concerns.
   But notice what's missing from the debate. Nobody argued that patients don't deserve to know. The argument was about how much effort knowing should cost.
   Which is exactly why you shouldn't wait for that argument to finish.""",
   src="OPTN Board of Directors summary, August 2025; OPTN Region 8 summer 2025 regional meeting summary")
sc("e5bs4", "What should exist", "Checking your status like a package",
   {"t": "checklist", "items": ["A patient ID number given at listing", "A secure portal or app showing real-time status", "The reason for any change, in plain words", "Your acceptance criteria, visible to you", "An alert when anything changes"]},
   """Here's what patients and advocates have been asking for. In 2024, a subcommittee of the national Patient Affairs Committee discussed giving each candidate
   an identifier at listing, so they could check their status through a phone application or a recorded line. In public comments, a family organization called for
   a secure national platform where candidates and caregivers could log in and see their real-time waitlist status. Think about that.
   You can track a twenty-dollar package across the country, minute by minute. But a patient waiting years for a kidney can't look up, on their own,
   whether they're even eligible for offers today. Until that tool exists, your written status letter is the closest thing you have to a tracking number.""",
   src="OPTN PAC subcommittee call summary, Sept 17, 2024; public comment by Transplant Families, Oct 3, 2025")
flush()

# ---------------- e6 ----------------
ch("e6", "The rules, finally catching up")
sc("e6s1", "Fourteen years", "A long road to a simple letter",
   {"t": "timeline", "ev": [["Nov 2012", "Coordinators committee unanimously backs notifying long-inactive patients"], ["Mar 2020", "COVID guidance: no patient notice needed for individual inactivation"], ["Mar 2023", "Patient Affairs Committee raises the alarm"], ["Aug–Oct 2025", "National proposal: notice within 10 business days"], ["Jul 1, 2026", "Medicare rule takes effect at IOTA model hospitals"]]},
   """Here's how long it has taken to require something as simple as a letter. In November 2012, the national coordinators committee
   unanimously supported developing a policy to notify candidates who had been inactive for twelve consecutive months. A year of silence would trigger a notice.
   It didn't become policy. In March 2020, early in the pandemic, guidance to programs said plainly that patient notification was not required
   when an individual candidate was made inactive. In 2023, the Patient Affairs Committee raised concerns about the size of the inactive list and whether patients knew.
   In 2025, a national proposal finally went out for public comment: written notice within ten business days of any change between active and inactive.
   And in 2026, Medicare moved first.""",
   src="OPTN TCC report to the Board, Nov 2012; UNOS COVID-19 inactivation FAQ, Mar 2020; OPTN PAC summary, Mar 2023; OPTN public comment, 2025")
sc("e6s2", "What's required now", "The new Medicare requirement",
   {"t": "checklist", "items": ["Covers Medicare patients at hospitals in the IOTA model", "Notice within 10 days of becoming ineligible for offers", "Must give the reason", "Must explain how to be reactivated", "Copies to your dialysis facility and nephrologist"]},
   """In May 2026, Medicare finalized updates to its Increasing Organ Transplant Access model, called IOTA, a mandatory payment model
   for many kidney transplant hospitals. Starting with the model year that began July 1, 2026, participating hospitals must notify a waitlisted Medicare patient
   within ten days when that patient becomes ineligible for organ offers. The notice must include the reason and information about reactivation.
   And the hospital must also notify the patient's dialysis facility and nephrologist or managing clinician, when applicable.
   That last part matters more than it sounds. It means the people who see you three times a week can help you fix what's blocking you.""",
   src="CMS, IOTA Model Performance Year 2 final rule quick reference, 2026; Federal Register, June 1, 2026")
sc("e6s3", "What's still missing", "The gaps that remain",
   {"t": "split", "l": {"h": "Covered now", "items": ["Medicare patients", "At IOTA model hospitals", "When made ineligible for offers"]},
    "r": {"h": "Not guaranteed by that rule", "items": ["Private insurance or Medicaid alone", "Hospitals outside the model", "Your acceptance criteria and declined offers"]}},
   """Now the honest part. That Medicare rule doesn't cover everyone. It applies to Medicare beneficiaries at hospitals in the model.
   If your coverage is private insurance or Medicaid alone, or your hospital isn't in the model, that rule doesn't guarantee you a letter.
   The broader national proposal, which would apply to every program and every patient, went through public comment in the fall of 2025
   and went back to committee for review. When we checked for this session, we could not confirm that it had been adopted, so look it up yourself on the network's website.
   And Medicare also proposed telling patients about organ offers declined on their behalf. That part was not finalized after hospital groups objected.
   So the safest rule is still the oldest one: don't wait for a letter. Ask for one.""",
   src="CMS IOTA final rule, 2026; American Hospital Association news, May 29, 2026; OPTN public comment record, 2025")
sc("e6s3b", "Read the fine print", "“If not redundant”",
   {"t": "title", "h": "“Unless redundant with existing HHS guidance”", "sub": "The exception written into the Medicare notice rule"},
   """One more detail, because details are where patients lose. The Medicare notice requirement includes an exception: the notice is required
   unless it would be redundant with existing guidance from the Department of Health and Human Services. In plain terms, if a national notice rule
   that covers the same thing is adopted, hospitals won't have to send two letters for one change. That's reasonable. But it also means
   the shape of your protection may change as the rules evolve. So don't memorize a rule. Build a habit. Every three months, ask for your status in writing.
   If a letter arrives on its own, wonderful. Compare it to your log. If it doesn't, you'll have asked anyway, and you'll never be the last to know.""",
   src="CMS, IOTA Model Performance Year 2 final rule quick reference, 2026")
sc("e6p2", "Live pulse", "Quick pulse",
   {"t": "title", "h": "Live pulse", "sub": "Your answer goes to the Foundation"},
   """Another quick pulse, and again, it goes straight to the Foundation. Has your transplant program ever shown you the acceptance criteria on your record,
   the donor ages, sizes, and limits it has set for you?""",
   poll={"p": "Has your program ever shown you the acceptance criteria set on your record?",
         "o": ["Yes, in writing", "They mentioned it once", "Never", "I'm not on a list, or I'm a professional"]})
sc("e6s4", "Checkpoint", "Test yourself",
   {"t": "title", "h": "Checkpoint", "sub": "Who has to tell you?"},
   """One more checkpoint.""",
   q={"p": "Under Medicare's 2026 IOTA rule, who else must be told when a waitlisted Medicare patient becomes ineligible for offers?",
      "o": ["Nobody else", "The patient's employer", "The patient's dialysis facility and nephrologist, when applicable", "The organ procurement organization"],
      "a": 2, "why": "Participating hospitals must notify the patient within 10 days, with the reason and reactivation information, and also notify the dialysis facility and nephrologist or managing clinician when applicable."})
flush()

# ---------------- e7 ----------------
ch("e7", "The written questions that force an answer")
sc("e7s1", "The status letter", "One page, five questions",
   {"t": "checklist", "items": ["Am I active or inactive today, and since what date?", "What reason code is entered, in plain words?", "What steps make me active, who owns each, by when?", "What acceptance criteria are on my record?", "Please copy my nephrologist and social worker."]},
   """Here's the core of tonight. One page. Five questions. Send it to your transplant coordinator through the patient portal or by mail, and keep a copy.
   One: am I active or inactive today, and since what date? Two: what reason code is entered for me, explained in plain words?
   Three: what specific steps would make me active, who is responsible for each one, and by what date? Four: what acceptance criteria are on my record,
   including donor age, size, distance, and quality limits? Five: please send a copy of your answer to my nephrologist and my dialysis social worker.
   Why writing? Because a phone call leaves no record, and a written answer creates one. A record is what turns a vague reassurance into a commitment.""",
   tip={"h": "Send the five-question status letter", "t": "Through your patient portal, ask: am I active (since what date), what reason code, what steps by whom and when, what acceptance criteria, and please copy my nephrologist and social worker."})
sc("e7s1b", "Word for word", "A letter you can send tonight",
   {"t": "quote", "q": "Please confirm in writing my current waitlist status, its start date, the reason code, each step to activation with its owner and due date, and my acceptance criteria.",
    "by": "Sample request to send through your patient portal"},
   """If you'd like the exact words, here's a version you can copy tonight. Please confirm in writing my current waitlist status and the date it began.
   If I am inactive, please tell me the reason code that was entered and explain it in plain language. Please list each step needed for me to become active,
   who is responsible for it, and the expected completion date. Please also list the acceptance criteria currently set on my record,
   and when they were last reviewed. Please copy my nephrologist and social worker on your reply. Thank you.
   That's it. No anger, no accusations, no legal language. Just a precise request for information the program already has.
   Date it, keep a copy, and put a reminder in your calendar for two weeks from today.""",
   tip={"h": "Copy the sample letter", "t": "Please confirm in writing my current waitlist status and its start date; if inactive, the reason code in plain language; each step to activation with owner and due date; my acceptance criteria and when last reviewed. Please copy my nephrologist and social worker."})
sc("e7s2", "The rhythm", "Make it routine",
   {"t": "flow", "steps": ["Ask in writing", "Get the answer", "Calendar every step", "Follow up in 30 days", "Escalate if stuck"], "hi": 2},
   """Then turn it into a rhythm. Once you have the answer, put every step on a calendar, with the owner's name next to it.
   Thirty days later, follow up in writing: which of these steps are done? What's still open? Do this every quarter, even if you're active,
   because status can change without warning. Care partners, this is a job you can own completely. Keep a simple log: the date you asked,
   the answer, the reason code, and the next step. When a program sees that someone is tracking dates, things tend to move.
   Not because anyone is threatened. Because a tracked task is harder to forget than an untracked one.""")
sc("e7s3", "When you're stuck", "The escalation ladder",
   {"t": "flow", "steps": ["Your coordinator", "Program administrator or patient advocate", "OPTN patient services line", "HRSA complaint", "A second program"], "hi": -1},
   """If your questions go unanswered, climb the ladder in order. Start with your coordinator. If nothing changes in two weeks, write to the program's administrator
   or the hospital's patient advocate, and attach your first letter. Next, the national patient services line. As of 2026, that number is
   one, eight six six, six seven eight, six four one one, staffed on weekdays. They can't look up your personal status,
   but they can explain your rights and take a concern about your program. Concerns about practices can also go to HRSA, the federal agency that oversees the network.
   And the last rung is one many people never hear about: getting evaluated at a second program. For kidney candidates, accrued waiting time can follow you.""",
   src="OPTN Patient Information Letter, updated February 6, 2026; HRSA OPTN complaint channel",
   tip={"h": "Save the patient services number", "t": "The OPTN patient services line is 1-866-678-6411 (1-866-OPTN-411), weekdays. They can't see your status, but they can explain your rights and take a concern about your program."})
sc("e7s3b", "The last rung", "A second program",
   {"t": "checklist", "items": ["You can be evaluated at more than one program", "Each program decides on its own", "Ask about transferring waiting time", "Compare how fast programs finish evaluations", "Check program reports at srtr.org"]},
   """Let's talk about that last rung, because it's the one with the most power and the least publicity. You are not required to stay with one program.
   You can ask to be evaluated somewhere else, and each program makes its own decision. Some people list at more than one program at the same time,
   and some move entirely. When programs close, the rules already talk about transferring accrued waiting time to another hospital,
   and that same option is something to ask about directly if you move. Ask each program how long its evaluations typically take, and how it handles inactive candidates.
   The Scientific Registry of Transplant Recipients publishes program reports at srtr.org. A program that knows you have options tends to return your calls.""",
   src="OPTN patient notification requirements for program inactivity; SRTR program-specific reports",
   link={"label": "Compare programs by state", "href": "kidney-transplant-centers.html"})
sc("e7s4", "Checkpoint", "Test yourself",
   {"t": "title", "h": "Checkpoint", "sub": "Pick the strongest move"},
   """Let's test it.""",
   q={"p": "Which request is most likely to reveal whether you're parked?",
      "o": ["“Is everything okay with my listing?”", "“Please tell me in writing my status, since what date, the reason code, and the steps with owners and dates.”", "“Can you call me if anything changes?”", "“How long is the average wait?”"],
      "a": 1, "why": "Vague questions invite reassurance. A written request for status, start date, reason code and owned steps asks for facts already in your record, and creates a paper trail."})
flush()

# ---------------- e8 ----------------
ch("e8", "For care partners")
sc("e8s1", "Your role", "The person who keeps the record",
   {"t": "checklist", "items": ["Get named on a release so the program can talk to you", "Keep the status log and every letter", "Track test dates and when results expire", "Join the calls with a written list", "Ask who replaces the coordinator during absences"]},
   """Care partners, this part is for you. First, make sure the program can legally talk to you. Ask for the release or authorization form
   that names you, and get a copy. Second, you keep the record: the status log, every letter, every reason code. Third, track test dates,
   and ask the program which results expire and when, because a test done fourteen months ago may need to be repeated before reactivation.
   Fourth, join calls with a written list. And fifth, remember the case HRSA described, where two patients waited longer because of a gap during a staff absence.
   So ask: when my coordinator is out, who covers my file? It's a fair question, and the answer tells you a lot about the program.""",
   src="HRSA letter to the OPTN Board, December 18, 2025")
sc("e8s2", "Language that works", "Firm, calm, specific",
   {"t": "split", "l": {"h": "Instead of", "items": ["“Why hasn't anyone called us?”", "“This is ridiculous.”", "“Is she still on the list?”"]},
    "r": {"h": "Try", "items": ["“What's the next step, and who owns it?”", "“Can you confirm that date in writing?”", "“Is she active today, and since when?”"]}},
   """A word on tone. Frustration is completely justified. But the words that move a file are calm and specific. Instead of asking why nobody called,
   ask what the next step is and who owns it. Instead of saying this is ridiculous, ask the coordinator to confirm the date in writing.
   And instead of asking whether your loved one is still on the list, which invites a yes even if she's parked, ask whether she's active today, and since when.
   Specific questions get specific answers. And specific answers can be checked. You're not being difficult. You're being precise.
   And precision is the thing this system respects most, because it's the thing it's measured on.""")
sc("e8s3", "For professionals", "Nephrologists, social workers, dialysis teams",
   {"t": "checklist", "items": ["Ask programs for each patient's status and reason", "Keep a shared list of who is inactive and why", "Track the open step and its owner", "Use the IOTA copies when they arrive", "Help patients send their status letter"]},
   """If you're a nephrologist, a social worker, or part of a dialysis team, you're in a unique spot. You see patients far more often than the transplant program does.
   Under the 2026 Medicare rule, IOTA hospitals must copy the dialysis facility and the nephrologist or managing clinician when a Medicare patient becomes ineligible for offers.
   Use those copies. Keep a simple shared list of which of your patients are inactive, the reason, the open step, and who owns it.
   Many incomplete workups stall on things your team can help with: a missing test result, a referral, a form.
   And help patients send their own status letters. The registry's authors called for better communication about waitlist status.
   You can be that communication.""",
   src="CMS IOTA PY2 final rule, 2026; SRTR, Lyden et al., WTC 2025 poster")
flush()

# ---------------- e9 ----------------
ch("e9", "Your next seven days")
sc("e9s1", "This week", "Seven days, five actions",
   {"t": "checklist", "items": ["Send the five-question status letter", "Ask for your acceptance criteria", "Confirm your waiting time start date", "Start a status log", "Save 1-866-678-6411 in your phone"]},
   """Let's turn this into a plan for the next seven days. Send the five-question status letter. Ask for your acceptance criteria and when they were last reviewed.
   Confirm the date your waiting time started and what it was based on. Start a simple status log, on paper or in your phone.
   And save the national patient services number, one eight six six, six seven eight, six four one one. If you're active and everything checks out, wonderful.
   You'll have it in writing, and you'll sleep better. If you're parked, you'll know why, who owns each step, and when. Either way, you'll never again
   be in the position the system itself described, of not being aware of your status, its reasoning, or its impact.""")
sc("e9s2", "Thank you", "Next time: protecting the scorecard",
   {"t": "title", "h": "Next session", "sub": "Tuesday, December 22 · 8 PM Eastern · Protecting the Scorecard"},
   """Thank you for spending this hour with me. Next Tuesday, December twenty-second, at eight Eastern, we'll look at what happens when programs are graded
   on their outcomes, and how a report card can quietly shape who gets offered a kidney and who doesn't. Bring your questions.
   And between now and then, send your letter. Use the buttons on your screen to email yourself tonight's action plan, ask me a question,
   or share this session with someone who needs it. Every person who asks for their status in writing makes it a little harder for anyone to stay parked in silence.""",
   offer=True, link={"label": "Volunteer with the Foundation", "href": "cif-volunteer-page.html"})
flush()

OUT = {
    "title": "Parked: The Inactive List Nobody Tells You About",
    "subtitle": "What inactive really means, how people get parked, and the written questions that force an answer",
    "voice": "am_michael",
    "date": "2026-12-17",
    "learn": [
        ["What inactive really means", "Registered, counted, and still skipped for every offer."],
        ["How the parked list grew", "The 2003 rule change and who was parked first."],
        ["Why people get parked", "The reason codes, and why most are fixable."],
        ["Active on paper", "Filters that block offers while your status says active."],
        ["The new 2026 rules", "Who must notify you now, and the gaps that remain."],
        ["Your status letter", "Five written questions, an escalation ladder, and a seven-day plan."],
    ],
    "chapters": CH,
    "offer": {"enabled": True, "href": "https://payhip.com/b/c3HCL",
              "kicker": "A tool for your waiting-list records",
              "text": "Track your lab trend, your key dates and your waiting-time file in one place, with ready-to-send letters."},
}
if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    d = os.path.join(root, "webinar", "episodes", "2026-12-17"); os.makedirs(d, exist_ok=True)
    json.dump(OUT, open(os.path.join(d, "script.json"), "w"), ensure_ascii=False, indent=1)
    w = sum(len(s["say"].split()) for c in CH for s in c["scenes"])
    print("scenes", sum(len(c["scenes"]) for c in CH), "words", w)
