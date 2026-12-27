"""Judgements from the December 2026 lesson audit. build_audit.py checks them and builds the page."""

# (verses, line, tier, why, who it helps, old wording, explanation draft)
ADD = [
 ("11:41-44", "When you have hurt someone, say so and ask to be forgiven.", "strong",
  "Nothing in the new set is about apologizing, which is the first thing most guilt calls for. Arjuna is speaking, so it is an exception to your rules, but the app already has this lesson today and the new set would lose it.",
  "guilt, remorse, a fight with someone close", "When you see you have wronged someone, apologize fully and plainly.",
  "Seeing who Krishna really is, Arjuna thinks of every careless joke and slight, and asks to be forgiven as a friend forgives a friend. He names what he did and makes no excuse for it. That is what a real apology sounds like."),
 ("2:20-25", "Hold on to what death cannot take from those you love.", "strong",
  "The new set asks grieving people to accept death (2:26-28) but never comforts them.",
  "grief, a death, an anniversary", "When grieving, hold to what death cannot touch in those you love.",
  "Krishna tells Arjuna that the deepest part of a person was never born and does not die. Weapons can't cut it and fire can't burn it. Whatever you believe about that, love is not undone by a death."),
 ("6:30", "Remember that you are never truly alone.", "strong",
  "New find; not in any old set. Every lesson for loneliness asks the lonely person to reach out or see themselves in others. None offers company. This reads the verse a little freely: Krishna is speaking of himself.",
  "lonely, abandoned, rejected", "",
  "Krishna says that someone who sees him everywhere is never separated from him, nor he from them. Feeling alone is real, but it is not the whole truth about you. Something holds you together with everything else."),
 ("16:5", "Don't lose heart; there is real good in you.", "strong",
  "New find. Right after listing the qualities of good and bad people, Krishna stops to reassure Arjuna: \"Grieve not, for you are born with divine endowments.\" The new set skipped it as part of the scene, but it is Krishna's own direct comfort.",
  "ashamed, inferior, inadequate, foolish", "Embrace your divine qualities for true liberation.",
  "Krishna has just described the best and worst in people, and he sees that Arjuna may be wondering which he is. So he tells him not to grieve, because the good is already in him. The people who worry about this are often the ones with the least to fear."),
 ("2:6-8", "When you feel lost, ask for guidance.", "strong",
  "This is the turning point of the whole book: the teaching starts only when Arjuna asks. The nearest new line, \"Approach life with humility, ready to learn\", is about attitude, not about asking for help.",
  "confused, overwhelmed, helpless", "When you are truly lost, ask plainly to be taught.",
  "Arjuna is a great warrior, and he says plainly that he is confused and asks to be taught. Everything Krishna teaches comes after that sentence. Asking for help is where the Gita begins."),
 ("18:66", "When you have done all you can, let go and trust.", "strong",
  "Krishna's closing promise, and one of the best-known verses. I earlier called this a repeat of 11:32-34. Going feeling by feeling changed my mind: nothing else comforts someone who feels powerless. \"Do your part\" asks more of them.",
  "powerless, helpless, overwhelmed", "When you have done all you can, lay the burden down and trust.",
  "Near the very end, after all his teaching, Krishna tells Arjuna to take refuge in him and not to grieve. There is a point where the next right thing is to stop carrying it alone. You are allowed to reach that point."),
 ("2:13", "Meet change as a natural part of life.", "strong",
  "Aging, retiring, moving and children growing up have no lesson of their own. You approved \"Accept change as the nature of life\" for 2:20-25 in the V3 set; 2:13, childhood to youth to old age, is the clearer verse for it.",
  "nostalgia, a big life change, getting older", "Embrace change as a natural part of life.",
  "Krishna points to something everyone has lived through: the child becomes the youth, and the youth grows old, and you are still you. You have already come through more change than you remember. This one is part of the same life."),
 ("2:31-33", "Stand up for what is right, even when it is hard.", "strong",
  "This is the plot of the Gita, and the new set has no line for it. Today someone who picks \"Violated\" or \"Victimized\" is mostly told to accept, let go or forgive. The verse is about a warrior's duty to fight, so the explanation has to make clear it is not about violence.",
  "violated, victimized, treated unfairly", "Stand firm in your convictions and face challenges with courage.",
  "Krishna tells Arjuna that walking away from a just cause would be its own kind of wrong. For most of us this has nothing to do with battle. It means telling the truth about what happened, setting a limit, or asking for help to be safe."),
 ("2:59", "Let go of a craving by finding something better.", "optional",
  "The new set teaches pulling away from a craving, but not replacing it, which is the more useful half for a habit.",
  "habits, scrolling, relapse", "Swap a craving for something better; suppression leaves longing.", ""),
 ("2:50", "Do your work with skill and care.", "optional",
  "There is plenty on letting go of results and nothing on doing the work well. The verse ties skill to an even mind, so this is a looser reading.",
  "creative, capable, proud of your work", "Work with such complete skill and care that the work becomes yoga.", ""),
 ("18:76-77", "Return often to what fills you with wonder.", "optional",
  "The new set has very little plain joy. Here the narrator remembers what he heard and rejoices \"again and again\". He is the storyteller, not Krishna.",
  "joyful, delighted, amused, awe", "Cultivate joy through mindful remembrance.", ""),
 ("18:67", "Share your wisdom with those who want to hear it.", "optional",
  "A distinct idea about unwanted advice. The verse is about not teaching the Gita to people who mock it.",
  "wanting to fix someone", "Share wisdom only with those who are receptive.", ""),
]

# (verses, new line, why)
REWORD = [
 ("6:18-22", "Find the quiet in you that sorrow can't shake.",
  "Now nearly the same as 2:55-57 and 3:17-18. The verse has its own picture, a lamp where no wind blows, and says heavy sorrow can't move this peace. That also gives grief another line."),
 ("4:22", "Be content with what comes to you, and free of envy.",
  "Now says the same as 2:48 (steady in success and failure). The verse also says \"free from envy\", and the set has no line about envy."),
 ("6:40-45", "When you fall off the path, begin again; nothing is lost.",
  "Now the same as 2:40. This passage answers a different question: what happens to someone who tries and falls away. The old line said so."),
 ("6:29-32", "Feel another's joy and pain as if they were your own.",
  "One of three lines that say to see yourself in every being. 6:32 is about feeling with people, and the old line said it better."),
 ("6:7-8", "Stay the same person in praise and in blame.",
  "Now the same as 2:14-15. The verse names honor and dishonor, and the set has no line about praise and criticism."),
 ("8:6-8", "Fill your mind with what you want to grow toward.",
  "Close to 12:6-8, \"Keep your mind set on what truly matters.\" The verse says we go toward what we constantly think of."),
]

# (verses, keep instead, why)
REMOVE = [
 ("3:17-18", "2:55-57", "\"Find your contentment within\" is already 2:55-57, and this verse is about someone who has no duties left."),
 ("4:19-21", "5:10-12", "Same teaching as 5:10-12 and 2:47."),
 ("4:23-24", "9:27-28", "\"Do your work as an offering to something larger\" is 9:27-28 and 3:8-9 again."),
 ("5:7-9", "3:27-28", "Not being the only doer is 3:27-28."),
 ("6:1-4", "5:1-6", "Almost word for word 5:1-6."),
 ("18:9", "3:19", "Doing what needs doing, without attachment, is 3:19."),
 ("18:13-17", "11:32-34", "\"Do your part, and remember you never act alone\" is 11:32-34 and 3:27-28."),
 ("18:20-22", "13:28-29", "Seeing the same life in every being is 13:28-29, 4:35 and 5:18."),
]

# (verses, old or plainer wording, why)
WORDING = [
 ("4:36-38", "No mistake puts you beyond learning your way back.", "From the V3 set. Warmer, and it speaks to someone who feels guilty."),
 ("12:9-10", "When the ideal is out of reach, take the step within reach.", "From the V3 set. It keeps the verse's real point: there is always an easier step."),
 ("10:8-9", "Keep company with those who help you grow.", "Based on the older lines. \"Enlighten one another\" isn't how people talk."),
 ("3:37-41", "Feeding a craving never satisfies it.", "Based on the older lines. The verse calls desire insatiable, like fire, and 16:21-22 already covers anger."),
 ("2:26-28", "Accept what can't be changed; fighting it only adds pain.", "Based on the older lines. The reason for accepting is in the line itself."),
]

# (verses, need or "main", problem, suggested text)
FIXES = [
 ("5:7-9", "main", "wrong", "Krishna describes a clear-minded person who sees, hears, and works while thinking, \"I do nothing at all.\" Without the ego's running commentary, action becomes lighter."),
 ("3:27-28", "main", "wrong", "Krishna says that every action comes from many forces of nature working together, though the ego thinks, \"I am the doer.\" Seeing this loosens both pride and blame."),
 ("6:40-45", "worth", "wrong", "Falling away is common enough that Arjuna asked about it. The answer he got was full of hope."),
 ("2:26-28", "grief", "risky", "You can't argue with a loss, and you don't have to be at peace with it today. Letting it be real, a little at a time, leaves you more room to love what was."),
 ("2:47", "anger", "assumes", "You can do everything right and still be treated unfairly. What you gave was honest, and that part is still yours."),
 ("4:22", "anger", "assumes", "This isn't what you wanted, and it may not be fair. You can say so, stay steady, and then decide what to do about it."),
 ("4:33", "anger", "assumes", "Something in this hurt, and it may also have shown you something. Keep what you learned, even while you put the anger down."),
 ("5:10-12", "anger", "assumes", "It's fine to say that you deserved better. But don't let how they acted spoil the good in what you gave."),
 ("12:11-12", "anger", "assumes", "It didn't go the way it should have, and that is a real disappointment. Peace doesn't have to wait until it's put right."),
 ("18:26-28", "anger", "assumes", "Someone else's choices don't have to decide how you work or who you are. Keep your energy for what you care about."),
 ("3:27-28", "anger", "assumes", "Many things led to this moment, and not all of them were about you. You can speak up about it without bitterness."),
 ("2:58-61", "restless", "assumes", "Make the pull a little harder to answer, and put some distance between you and it. Drawing back gently works better than fighting it."),
 ("6:16-17", "restless", "assumes", "You don't have to fix everything at once. Bring one thing back to a size that leaves you well."),
 ("6:40-45", "restless", "assumes", "What you have already practiced is still part of you. You aren't back at the start; you are continuing."),
 ("16:21-22", "restless", "assumes", "You know this pull and where it leads. Turning from it once is an act of care for yourself."),
 ("18:33-35", "restless", "assumes", "It's hard to choose well when you're worn down. Decide while your will is fresh, and make the good choice the easy one."),
 ("18:36-39", "restless", "assumes", "The hard part often comes first, and it doesn't last. What you're working toward gets sweeter with time."),
 ("9:26", "tired", "assumes", "You can't do everything, and you don't have to. One small thing done with love is enough for today."),
 ("4:23-24", "tired", "assumes", "Everyday work can feel invisible. Treated as an offering, even the smallest part of it has meaning."),
 ("12:11-12", "tired", "assumes", "Notice how much energy goes into needing it to turn out a certain way. You could use some of it to rest."),
 ("12:18-19", "alone", "assumes", "It takes time to feel at home with people or in a place. Part of home is already with you, in how you live each day."),
 ("8:6-8", "grief", "assumes", "What you loved can stay with you through ordinary days. Remembering is one way of keeping what matters."),
 ("4:34", "worth", "assumes", "Not knowing everything is not a failing. It makes you a learner, and asking is how learners grow."),
 ("5:7-9", "worth", "assumes", "Feeling not good enough often comes from watching yourself. Turn your attention back to what you're doing, and the watcher grows quiet."),
 ("7:27-28", "lost", "assumes", "Fear and wanting each tell a story about where to go. Set both aside for an hour and look at the plain facts."),
]
FIX_LABEL = {"wrong": "Not what the verse says", "risky": "Could hurt", "assumes": "Assumes details"}

# Feeling -> need today, best lessons in order, grade, comment. "+" marks a lesson from ADD.
# good = right lesson, verse and note exist; note = lesson fits, but its note is missing or doesn't;
# sort = lesson exists, but the app sorts the feeling into the wrong group; gap = the lesson itself is missing.
FEELINGS = """
Sad > Lonely > Isolated | 10:8-9 5:25 +6:30 | good |
Sad > Lonely > Abandoned | +6:30 6:5-6 12:13 | gap | Nothing says "you are not alone". The others ask them to reach out.
Sad > Vulnerable > Fragile | 2:14-15 2:2-3 +18:66 | good |
Sad > Vulnerable > Victimized | +2:31-33 11:55 6:9 | gap | In the test, the new lessons gave "Accept what comes" first. That is the wrong thing to hear.
Sad > Despair > Powerless | +18:66 12:9-10 2:14-15 | gap | "Little by little" helps, but nothing says they can stop carrying it.
Sad > Despair > Grief | 14:22-25 10:10-11 +2:20-25 | good | Strong notes. The comfort lesson is still missing.
Sad > Guilty > Remorse | +11:41-44 4:36-38 9:30-31 | gap | Forgiving yourself is covered; apologizing isn't.
Sad > Guilty > Ashamed | 5:18 9:30-31 +16:5 | good |
Sad > Depressed > Empty | 14:10-13 10:10-11 6:16-17 | good |
Sad > Depressed > Inferior | 5:18 13:28-29 3:35 | good |
Sad > Hurt > Let down | 2:26-28 16:3 6:9 | good |
Sad > Hurt > Agonized | 14:22-25 2:14-15 5:20 | good |
Mad > Critical > Skeptical | 4:40-42 18:63 4:34 | sort | Sorted as anger. It is doubt, so it belongs with "lost".
Mad > Critical > Judging | 7:27-28 3:25-26 4:11 | sort | Sorted as anger at being wronged. It belongs with "conflict".
Mad > Distant > Withdrawn | 18:54 10:8-9 3:25-26 | good |
Mad > Distant > Numb | 10:10-11 14:22-25 14:10-13 | good |
Mad > Frustrated > Annoyed | 12:15 5:23 13:8-12 | good |
Mad > Frustrated > Bitter | 16:3 11:55 6:9 | good |
Mad > Aggressive > Hostile | 11:55 5:23 6:9 | good |
Mad > Aggressive > Furious | 5:23 14:19-20 18:25 | good |
Mad > Hateful > Rage | 5:23 3:37-41 14:19-20 | good |
Mad > Hateful > Violated | +2:31-33 12:13 | gap | Acceptance or forgiveness should never come first here.
Mad > Hurt > Jealous | 10:41 3:35 4:22 | good |
Mad > Hurt > Bashful | 18:59-60 5:18 16:1 | good |
Scared > Anxious > Worried | 3:30 2:47 11:32-34 | good |
Scared > Anxious > Afraid | 2:2-3 4:10 18:30-32 | good |
Scared > Insecure > Inadequate | 12:9-10 9:26 +16:5 | good |
Scared > Insecure > Inferior | 5:18 13:28-29 3:35 | good |
Scared > Swamped > Helpless | +2:6-8 +18:66 12:9-10 | gap | They need permission to ask for help.
Scared > Swamped > Small | 13:28-29 2:2-3 5:18 | sort | "Swamped" and "Small" aren't in the list, so it falls back to worry. It belongs with "worth".
Scared > Rejected > Weak | 2:2-3 12:9-10 13:28-29 | good |
Scared > Rejected > Submissive | 18:63 3:35 18:59-60 | good |
Scared > Confused > Baffled | 14:10-13 4:40-42 +2:6-8 | good |
Scared > Confused > Discouraged | 2:40 6:40-45 12:9-10 | sort | Sorted as sadness, so it can never reach "no sincere effort is ever lost". It belongs with "worth".
Scared > Embarrassed > Foolish | 6:5-6 4:34 12:13 | good |
Scared > Embarrassed > Shy | 18:59-60 16:1 5:18 | good |
Joyful > Playful > Amused | 10:8-9 10:41 +18:76-77 | good | Fits, though nothing in the set is really playful.
Joyful > Playful > Spirited | 18:26-28 10:8-9 | good |
Joyful > Content > Peaceful | 6:18-22 2:64-66 12:14 | good |
Joyful > Content > Pleasant | 12:14 2:14-15 | good |
Joyful > Interested > Curious | 4:34 4:33 10:10-11 | note | "Ready to learn" is right, but its notes are for people who feel lost or not good enough.
Joyful > Interested > Inquisitive | 4:34 18:63 4:33 | note | Same as Curious.
Joyful > Proud > Achieved | 3:27-28 2:48 16:14-15 | good |
Joyful > Proud > Confident | 7:11 18:26-28 | good |
Joyful > Excited > Eager | 18:26-28 2:41 | good |
Joyful > Excited > Energetic | 18:26-28 5:25 | good |
Joyful > Cheerful > Delightful | 10:8-9 10:41 6:29-32 | good |
Joyful > Cheerful > Optimistic | 2:40 9:30-31 18:26-28 | note | "Trust that no sincere effort is lost" has no note for hope.
Powerful > Respected > Valuable | 5:18 13:28-29 3:10-13 | note | Its notes are for people who feel worthless.
Powerful > Respected > Valued | 3:10-13 3:20-24 | good |
Powerful > Courageous > Daring | 16:1 18:25 2:2-3 | note | "A fearless and honest heart" has no explanation at all yet.
Powerful > Courageous > Bold | 7:11 16:1 | good |
Powerful > Proud > Achieved | 3:27-28 2:48 16:14-15 | good |
Powerful > Proud > Important | 3:27-28 16:14-15 3:20-24 | good |
Powerful > Creative > Ingenious | 18:45-46 +2:50 10:41 | note | Nothing yet speaks to making things.
Powerful > Creative > Versatile | 18:59-60 18:45-46 +2:50 | note | Its notes are for people who feel lost.
Powerful > Aware > Present | 2:14-15 4:16-18 | good |
Powerful > Aware > Focused | 2:41 6:23-26 | note | "One clear purpose" only has notes for lost, restless and tired.
Powerful > Confident > Capable | 7:11 5:25 | good |
Powerful > Confident > Secure | 12:14 7:11 | good |
Peaceful > Thankful > Grateful | 3:10-13 9:27-28 | good |
Peaceful > Thankful > Blessed | 3:10-13 5:25 9:27-28 | good |
Peaceful > Loving > Tender | 12:13 10:10-11 16:2 | note | "Meet every being with kindness" has no note for someone already feeling love.
Peaceful > Loving > Empathic | 6:29-32 5:25 | good |
Peaceful > Trusting > Receptive | 4:34 14:22-25 | note | Its notes don't fit someone who feels open.
Peaceful > Trusting > Patient | 6:23-26 3:25-26 | note | Patience is in the verse, but its notes are for worry, grief and distraction.
Peaceful > Nurturing > Supportive | 5:25 3:25-26 | good |
Peaceful > Nurturing > Caring | 5:25 16:17 | good |
Peaceful > Serene > Calm | 6:18-22 2:64-66 | good |
Peaceful > Serene > Content | 12:14 6:18-22 | good |
Peaceful > Hopeful > Optimistic | 2:40 9:30-31 18:26-28 | note | Same as Optimistic above.
Peaceful > Hopeful > Inspired | 10:41 18:26-28 | good |
Color > Anger | 5:23 14:19-20 | good |
Color > Anxious | 3:30 2:47 | good |
Color > Fear | 2:2-3 4:10 | good |
Color > Jealousy | 10:41 3:35 4:22 | good |
Color > Envy | 10:41 3:35 4:22 | good |
Color > Sad | 14:10-13 14:22-25 | good |
Color > Tired | 6:16-17 5:25 | good |
Color > Boredom | 4:16-18 12:14 | good |
Color > Shame | 5:18 9:30-31 +16:5 | good |
Color > Disgust | 7:27-28 2:64-66 | sort | Sorted as anger. It is aversion, which 7:27-28 is about.
Color > Calm | 6:18-22 2:64-66 | good |
Color > Relaxed | 6:18-22 12:14 | good |
Color > Content | 12:14 6:18-22 | good |
Color > Gratitude | 3:10-13 9:27-28 | good |
Color > Hope | 2:40 9:30-31 | note | No note for hope.
Color > Joy | 10:8-9 6:29-32 | good |
Color > Amusement | 10:8-9 10:41 | good |
Color > Love | 12:13 10:10-11 | note | No note for someone already feeling love.
Color > Awe | 10:41 +18:76-77 | good |
Color > Pride | 3:27-28 16:14-15 | good |
Color > Nostalgia | 14:22-25 8:6-8 +2:13 | good |
Color > Excitement | 18:26-28 10:8-9 | good |
"""

# What people type -> (need, best lessons, grade, comment)
TYPED = """
Worry about something coming up | worry | 3:30 2:47 11:32-34 | good | 29 notes to choose from.
Waiting for bad news (test results) | worry | 2:14-15 14:22-25 11:32-34 | good |
A death | grief | 14:22-25 9:26 +2:20-25 | gap | Good notes, but no lesson that comforts.
A breakup or divorce | grief | 18:49-53 2:26-28 +2:13 | good |
Feeling low for no reason | low | 14:10-13 14:22-25 | good | The smallest set (14 notes), but they are some of the best.
Passed over, or no credit for your work | anger | 2:47 5:10-12 12:11-12 | good |
Jealous of someone | anger | 10:41 3:35 4:22 | good |
Betrayed by someone | anger | 16:3 6:9 11:55 | good |
Bullied or treated unjustly | anger | +2:31-33 12:15 | gap | Every option is about letting go. None is about standing up.
Fighting with a partner or family | conflict | 12:15 18:54 13:8-12 | good |
Can't forgive someone | anger | 16:3 11:55 | good |
You hurt someone | guilt | +11:41-44 4:36-38 6:5-6 | gap | No lesson about apologizing.
Failed, or feel like a fraud | worth | 2:40 4:34 12:9-10 | good |
Hate how you look | worth | 6:5-6 17:5-6 13:28-29 | note | "Be disciplined, but kind to your body" is the right lesson and has no explanation yet.
Burnt out, or caring for someone | tired | 6:16-17 5:1-6 5:25 | good |
A decision to make | lost | 18:25 18:63 18:30-32 | good |
No sense of purpose | lost | 18:45-46 9:27-28 18:59-60 | good |
A big life change (retiring, moving) | lost | 9:27-28 +2:13 | gap | Nothing about change itself.
Too much at once, or need help | tired | +2:6-8 2:41 +18:66 | gap | Nothing says it's all right to ask.
Lonely | alone | 10:8-9 5:25 +6:30 | good |
Relapse, or a habit | restless | 6:40-45 5:23 +2:59 | good |
Putting things off | restless | 3:4-5 18:26-28 12:9-10 | note | "Find freedom through action" has no note for putting things off.
Can't focus or meditate | restless | 6:23-26 6:35-36 6:10-15 | good |
Grateful or happy | good | 3:10-13 9:27-28 12:14 | good |
"""

# Old ideas checked and left out: (old line, why)
LEFT_OUT = [
 ("When dread makes your body shake, admit it (1:28-30) · Admit when you are overwhelmed (1:45-47)", "Folded into \"When you feel lost, ask for guidance\". Chapter 1 is Arjuna's despair, which the Gita goes on to answer."),
 ("Look at who is on the other side (1:21-26) · Refuse a victory that would cost the people it is for (1:32-35) · Hold your standard (1:38-39)", "These are Arjuna's reasons for giving up. Krishna disagrees with him."),
 ("Make peace with any outcome before you begin (2:38)", "Good line, but \"Keep an even mind in success and failure\" already covers it."),
 ("A wandering attention carries the mind off course (2:67)", "Covered by \"Gently bring the wandering mind back.\""),
 ("Practice a little every day (8:14) · Dare to be the one in a thousand (7:3) · Hold to concrete practice (12:2-5)", "Covered by \"Train the restless mind with practice\" and \"even if it is little by little\"."),
 ("Judge an act by what it leaves behind (14:16-17) · Choose aims that endure (7:21-23)", "Covered by \"Choose the joy that is hard at first and sweet in the end.\""),
 ("Every sincere reason for beginning is noble (7:16-18)", "Kind, but the verse is ranking types of devotees."),
 ("Let what is vaster than you humble you (11:12-14)", "Covered by \"Recognize the sacred in everything great.\""),
 ("Many paths lead to understanding (13:24-26)", "You already removed it as a repeat of 4:11."),
 ("Test wisdom in your own experience (9:1-2) · A truth lived outranks a truth studied (6:46)", "Covered by \"Let your wisdom show in how you live.\""),
 ("Where wisdom and effort come together, things go well (18:78)", "Closing praise, and more a promise than a way to live."),
 ("The other lines in the original 396", "Mostly the same few ideas in different words: more than a quarter are some version of letting go of results, self-control or \"seek wisdom\". The ideas worth keeping are in the lists above."),
]
