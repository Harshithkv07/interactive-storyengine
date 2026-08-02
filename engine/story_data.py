"""
story_data.py — The Meridian Bank Siege
=========================================
25 confrontations. 5 acts. 3 endings. 5 major twists.
Full cinematic dialogue. A ruthless, calculating villain.
Every scene wired into all 4 DSA structures.
"""

from __future__ import annotations
from dsa_structures.binary_tree   import StoryBinaryTree, StoryNode
from dsa_structures.directed_graph import StoryGraph
from dsa_structures.linked_list   import HostageChain, Hostage
from dsa_structures.stack         import DecisionStack


# ══════════════════════════════════════════════════════════════════════
#  HOSTAGE CHAIN
# ══════════════════════════════════════════════════════════════════════

def build_hostage_chain() -> HostageChain:
    chain = HostageChain()
    chain.add_to_back(Hostage(
        "Tommy Reyes", 9, "stable",
        "Ava's nephew. Ghost found this out. He mentions the boy by name — not as a threat. As a fact. That's worse."
    ))
    chain.add_to_back(Hostage(
        "Dr. Priya Park", 52, "critical",
        "Cardiologist. Had a cardiac episode 40 minutes in. Needs her medication. Ghost has a reason to keep her alive."
    ))
    chain.add_to_back(Hostage(
        "Maria Santos", 34, "stable",
        "Bank teller. Has seen the transfer documents. Ghost considers her an ally, not a hostage."
    ))
    chain.add_to_back(Hostage(
        "James Okafor", 41, "injured",
        "Security guard. Tried to resist at the door. Ghost pistol-whipped him. Slow internal bleeding."
    ))
    chain.add_to_back(Hostage(
        "Eleanor Webb", 67, "stable",
        "Ghost's estranged aunt — he doesn't know she's here. She remarried, changed her name. A wildcard."
    ))
    chain.add_to_back(Hostage(
        "Richard Frost", 58, "stable",
        "Bank manager. Architect of the laundering. Ghost has a specific, terrible plan for him. He will not be released."
    ))
    return chain


# ══════════════════════════════════════════════════════════════════════
#  ALL 25 SCENES
# ══════════════════════════════════════════════════════════════════════

def _all_nodes() -> dict:
    """Return every StoryNode keyed by scene_id."""

    nodes = {}

    def N(sid, desc, ca, cb, ending=False):
        nodes[sid] = StoryNode(sid, desc, ca, cb, is_ending=ending)

    # ── ACT 1: FIRST CONTACT ─────────────────────────────────────────

    N("s01_first_call",
"""[14:07 — Meridian City Bank. 3rd floor. All exits sealed. 6 hostages.]
[You are Detective Ava Reyes. The hostage line connects on the first ring.]

The line opens. No greeting. Four seconds of silence — long enough that
the SWAT commander behind you shifts his weight. Then a voice.

Not panicked. Not aggressive. Controlled. Like a man who has rehearsed
this exact moment for two years.

GHOST:  "Detective Reyes. Badge number 4-4-1-Sierra. Your sister lives
         on Calloway Street. Your nephew Tommy — nine years old — is
         currently zip-tied to a chair on the third floor of this building.
         He was on a school field trip. I found that out six weeks ago
         and I chose this date because of it."

A pause. A child whimpers somewhere behind him.

GHOST:  "I'm not telling you that to threaten him. I'm telling you that
         so you understand — I do not improvise. Now. Shall we begin?"

The line stays open. He is waiting.""",
    "\"You have my full attention.\" [Acknowledge. Stay level.]",
    "\"Release the child and we'll talk.\" [Establish terms immediately.]"
    )

    N("s02a_open_channel",
"""[14:08 — Trust holds. He stays on the line.]

GHOST:  "Full attention. Good. Then write this down —
         Account 7-7-4-BN-9. That account received 4.1 million dollars
         on March 12th. Drug cartel money — Salazar network, eastern
         corridor. Laundered through Meridian's private wealth division.
         Through my father's pension fund."

The line hisses. He continues, quieter now.

GHOST:  "Raymond Webb. Retired Army mechanic. Forty-one years of savings.
         He got a letter on a Tuesday morning telling him his account held
         zero dollars. He had a stroke on Friday. He died in a state
         hospital eighteen months later — uninsured, because his pension
         paid for his insurance."

A longer pause. His breathing is measured.

GHOST:  "I am not here to rob this bank. I am here so that account number
         appears on the front page of every newspaper tomorrow morning.
         The question is whether Richard Frost confesses before I make
         him, or after. That part — I leave to you." """,
    "\"I hear you. What do you need from me right now?\"",
    "\"I need documentation. Can you prove this?\""
    )

    N("s02b_authority_clash",
"""[14:08 — He doesn't respond well to the script.]

GHOST:  "Release the child. Right on schedule. Page four of the manual."

A gunshot — not a pop, a detonation — thunders through the phone and
through the building walls simultaneously. The SWAT commander grabs
your shoulder. Screaming behind the line, brief, then silenced.

GHOST:  "That was the ceiling. I have twelve more rounds before I reload,
         and I reload in three seconds. The next time I hear the manual,
         the shot is lower."

His voice hasn't risen a single decibel through any of this.

GHOST:  "You have thirty seconds to decide who you actually are,
         Detective. The negotiator they trained — or the one who
         might actually be able to help someone today."

The SWAT commander is mouthing something at you. You ignore him.""",
    "Back down. \"Okay. I'm listening. Just talk to me.\"",
    "Hold ground. \"Firing that weapon tells me you're scared.\""
    )

    # ── ACT 1 CONVERGENCE ────────────────────────────────────────────

    N("s03_the_demand",
"""[14:11 — He lays out his terms for the first time.]

GHOST:  "Here is what I want. One live press conference. The mayor,
         the District Attorney, and Richard Frost — on camera — reading
         a prepared statement. The statement admits the fraud. Names the
         account. Names the cartel contact. Signed by Frost in his own hand."

He lets that sit for a moment.

GHOST:  "That is all I want. No money. No helicopter. No immunity deal
         for myself. I am not trying to escape this building, Detective.
         I am trying to make sure one piece of paper with one man's
         signature exists somewhere that cannot be buried."

The line crackles.

GHOST:  "Frost has been burying things for eleven years. I have been
         patient for two. I want you to understand the difference
         between those two numbers before you tell me what's possible." """,
    "\"That's not something I can arrange alone. Give me time.\"",
    "\"You know they'll never agree to that.\""
    )

    N("s04_calibration",
"""[14:15 — He asks you a direct question. There is no safe answer.]

GHOST:  "Let me ask you something, Detective. And I want the real answer —
         not the one that buys time, not the one that builds rapport.
         The one you actually believe."

A beat.

GHOST:  "Do you think I am bluffing?"

The line is completely silent. You can hear the ventilation system in
the bank. Somewhere behind him, someone is crying quietly.

GHOST:  "Because here is what I know about you. You served two tours as a
         military psychologist before the badge. You've closed fourteen
         hostage situations. Your closure rate is the best in this city.
         And every single one of those fourteen people — you read them
         correctly within the first ten minutes."

Another beat. Colder now.

GHOST:  "So I am asking — not the department, not the manual — I am
         asking Ava Reyes. Do you think I am bluffing?" """,
    "\"No. I think you've planned this down to the minute.\"  [Honest.]",
    "\"I think every person in that room wants to go home.\"  [Deflect.]"
    )

    # ── ACT 2: THE CLOCK STARTS ───────────────────────────────────────

    N("s05_medical_emergency",
"""[14:22 — Your field medic confirms: Dr. Park had a cardiac episode.]
[She needs nitroglycerine. She has maybe ninety minutes without it.]

You relay this to Ghost. Six seconds of silence.

GHOST:  "Priya Park. She treated my father once — twice, actually.
         He couldn't pay. She didn't charge him."

A pause that feels different from the others. Something human in it.

GHOST:  "There is a pharmacy three blocks east. Nitroglycerine tablets,
         0.4 milligrams. If you can get that medication to the front door
         in twenty minutes — I will release one hostage. Not a negotiating
         position. A statement of fact."

He adds, quieter:

GHOST:  "She should not be here. None of them should be here except Frost.
         That is the only thing about today I did not plan correctly." """,
    "\"Done. I'll have it there in fifteen. What's the hostage's name?\"",
    "\"Release someone first. Then I'll get the medication.\"  [Leverage.]"
    )

    N("s06_james_bleeding",
"""[14:31 — James Okafor's condition is deteriorating. Paramedics estimate
two hours maximum without intervention. His blood pressure is dropping.]

You tell Ghost. His response is immediate and flat.

GHOST:  "He grabbed for my weapon when I entered. I gave him three
         clear verbal warnings. That was his choice."

You wait. Then:

GHOST:  "I do not enjoy what happened to him. I want you to know that.
         But I also need you to understand that I cannot allow myself
         to feel responsible for every consequence of a plan I didn't
         make carelessly. Frost made this plan. Eleven years ago.
         I am simply the person who showed up to finish it."

A long pause.

GHOST:  "What would you like me to do, Detective? Specifically." """,
    "\"He was doing his job. The same way you were doing yours, once.\"",
    "\"His blood is on your hands, Marcus.\"  [Use his name. Risk it.]"
    )

    N("s07_dead_mans_switch",
"""[14:39 — Ghost mentions something, almost conversationally.]

GHOST:  "I should tell you about my vest. Not the firearm — the device
         on the left side. It pings a remote server every ninety minutes.
         If I fail to authenticate — whether because I'm dead, unconscious,
         or in custody — the server executes an upload."

He pauses.

GHOST:  "Four point one gigabytes. Complete laundering records. Names
         of three sitting senators, a federal judge, and your deputy
         police commissioner — all of whom received funds routed through
         Frost's network. Video evidence of two unsolved homicides.
         Forty-seven journalists. Three foreign governments. A blockchain
         ledger that cannot be altered retroactively."

The line is so quiet you can hear him breathing.

GHOST:  "I mention this not as a threat — you cannot threaten someone
         with the truth. I mention it so that when your SWAT commander
         suggests putting a bullet in me through the third-floor window,
         you have the correct information to make your decision." """,
    "\"How do I know that's real?\"  [Challenge him. Verify.]",
    "\"Then nobody wins if this goes wrong.\"  [Acknowledge it.]"
    )

    N("s08_sniper_moment",
"""[14:47 — Commander Holt's voice in your earpiece, low and urgent.]

HOLT:   "Reyes. Sniper has Ghost in the window. Third floor, northeast
         corner. He's been there eleven seconds. Clean shot. Your call.
         We need an answer in five."

Behind you, Lieutenant Graves is already nodding.

Through the phone line, Ghost is mid-sentence — something about
Raymond's last months in the hospital. He doesn't know about the sniper.
He's trusting that you're listening.

HOLT:   "Reyes. Four seconds."

If the shot is taken and it hits — the dead man's switch activates.
If it misses — Ghost knows. Everything changes.

HOLT:   "Three. Two." """,
    "\"Stand down. Absolutely not. Stand down NOW.\"  [Veto the shot.]",
    "Allow the shot. Let Holt make the call.  [Step back.]"
    )

    # ── ACT 3: THE UNRAVELLING ────────────────────────────────────────

    N("s09_marias_secret",
"""[15:02 — You push Ghost on Maria Santos. He pauses. Then:]

GHOST:  "Maria is not in danger."

A beat.

GHOST:  "She helped me map the building six months ago. Floor plans,
         vault access schedule, security rotation. She lost her brother
         to the Salazar network — the same money, different end of it.
         He was nineteen. He was not involved in the cartel. He just
         lived near someone who was."

His voice doesn't change. That's the terrible part.

GHOST:  "She knew what I was planning. She chose to be here today
         because she wants to be in the room when Frost says the words
         out loud. I did not ask her to stay. I told her she could leave.
         She said — and I am quoting — 'not until he says it.'"

A pause.

GHOST:  "You may want to revise your hostage count, Detective." """,
    "\"Is she a participant or a prisoner right now? Her choice.\"",
    "\"You put a civilian inside your operation. That's on you.\""
    )

    N("s10_frost_calls",
"""[15:09 — Your secondary line rings. You answer.]

A voice, barely above a whisper, ragged with fear:

FROST:  "Detective — it's Frost. Richard Frost. He doesn't know I have
         this phone, I found it under the desk — listen, whatever he
         tells you — I was following instructions from above. There are
         people above me. I have names. Real names. I can give you names
         that go all the way to federal level — but you have to get your
         SWAT team in here, you have to do it now before—"

The line clicks. Goes dead.

Then your primary line — Ghost's line — speaks:

GHOST:  "I heard that. The acoustics in here are excellent. I've known
         about that phone for forty minutes. I was curious what he
         would say when he got desperate enough to use it."

A pause.

GHOST:  "He has names. That part is true. Do you want to hear what
         he told me when I asked him the same question two hours ago?" """,
    "Tell Ghost you're going to verify Frost's claim. Stay transparent.",
    "Ask Ghost what Frost told him. Let him lead."
    )

    N("s11_ghost_gets_personal",
"""[15:17 — The negotiation drifts. Ghost asks you something unexpected.]

GHOST:  "Tommy. Your nephew. How is he doing in school?"

You don't answer.

GHOST:  "He's in third grade. He just started reading chapter books —
         his teacher, Mrs. Alvarez, says he's ahead of the class. You
         took him to the aquarium two months ago. He liked the octopus."

Your hands are cold.

GHOST:  "I'm not telling you this to frighten you. I'm telling you
         because I want you to understand the level of research I did
         before I walked through that door. Eighteen months. I know
         this city, this bank, this case — better than anyone alive
         except Frost. Possibly better than Frost."

He pauses.

GHOST:  "I'm also telling you because I want you to know that I have
         not touched him. I have not spoken to him. He is sitting
         in the corner reading — I believe it's a book about deep-sea
         fish. I thought you should know that." """,
    "\"Don't bring my family into this. That line doesn't move.\"",
    "Answer honestly. Tell him Tommy just finished his first chapter book."
    )

    N("s12_eleanor",
"""[15:28 — Ghost goes quiet mid-sentence. A different kind of quiet.]

The sound of footsteps. Something being picked up — a wallet, an ID.

Then, forty-five seconds of silence so complete you check the line
is still connected.

GHOST:  "There is a woman here. Eleanor... Webb."

He says the last name slowly, like he's not sure he heard it right.

GHOST:  "That was my father's name. Before she remarried. He had a
         sister — I was told she moved away when I was four. I was told
         she — I don't..."

His voice drops to something you have not heard from him before.
Not anger. Not calculation. Something cracked open.

GHOST:  "I didn't know she was in the city. I did not plan for this."

A long pause. When he speaks again, he sounds like a man who has just
realised the ground beneath him is not what he thought it was.""",
    "\"Marcus. Look at her. Is she okay? Talk to me.\"",
    "Say nothing. Give him the silence. Let him find it himself."
    )

    N("s13_the_crack",
"""[15:34 — He comes back. His voice is different. Thinner.]

GHOST:  "She's fine. Physically. She's — she recognised me. She said
         my name. My real name. Not Ghost. Marcus. The way my father
         used to say it."

A pause so long you count to twelve.

GHOST:  "I didn't account for this. In eighteen months of planning,
         I did not account for this one thing, and I want you to know
         that — I want you to know that I am aware of the irony of a
         man who planned everything discovering that he didn't plan
         everything."

His breathing has changed. Still controlled, but — different.

GHOST:  "She's asking me to stop. She's not crying. She's just looking
         at me and asking me to stop. She sounds exactly like him." """,
    "\"That tells me you still have limits. That matters more than you know.\"",
    "\"Then let her go. Right now. Prove it means something.\""
    )

    # ── ACT 4: BETRAYAL AND PRESSURE ─────────────────────────────────

    N("s14_feed_goes_public",
"""[15:41 — A uniform taps your shoulder and points at a laptop screen.]

Channel 7 News. Live. A partial audio feed of the negotiation — not
the whole thing, but fragments. Ghost's voice, saying the account number.
Frost's name. Raymond Webb. The cartel connection.

The chyron reads: BREAKING — EXCLUSIVE AUDIO FROM INSIDE THE SIEGE.

Your primary line crackles:

GHOST:  "Channel 7. I can see the lobby television from here. Someone
         on your side leaked this — either to humiliate me into acting,
         or to humiliate the department, or both. I'd like to know
         which before I decide whether it changes anything."

He pauses.

GHOST:  "You have eight minutes to get it pulled. I'm timing you.
         Not because it harms me — but because what you do in the
         next eight minutes tells me whether you actually have control
         of this situation, or whether you're performing control
         while someone else makes the real decisions." """,
    "\"I'm pulling it now. Eight minutes is enough. Stay on the line.\"",
    "\"It doesn't change what's between you and me. Focus on that.\""
    )

    N("s15_deputy_commissioner",
"""[15:52 — Lieutenant Graves pulls you off comms. His voice is very quiet.]

GRAVES: "The files in that switch — our intelligence unit confirmed it.
         They include Commissioner Harlan. If that data transmits,
         the department loses its head, three active federal cases
         collapse, and the DA resigns by morning. We need you to stall
         the upload. Whatever it takes. Whatever you have to say to him."

He holds your eyes. He is not asking.

You go back to the primary line. Ghost is waiting, exactly as you left him.

GHOST:  "You were gone four minutes and seventeen seconds. That's not
         a bathroom break. Someone gave you a new instruction."

He waits.

GHOST:  "I'll ask it plainly, Detective — are you still negotiating
         for the hostages, or have you been reassigned to negotiate
         for the files?" """,
    "Tell him the truth. \"Your data has people above me scared. You've already won that fight.\"",
    "Deny it. Stay professional. \"I'm here for the hostages. That's all.\""
    )

    N("s16_second_shot",
"""[16:04 — Without warning. A shot.]

Not the ceiling this time.

James Okafor — already injured, already weakened — cries out. Through
the phone you hear it viscerally. A deliberate graze across the shoulder.
Not fatal. Precise.

GHOST:  "That was not an accident. I want to be clear about that.
         That was a reminder — that I have been here for two hours,
         that three of my ninety-minute windows have passed, that
         I am still here because I chose to be, and that my patience
         has a mechanism."

His voice is still level. That's the most frightening thing.

GHOST:  "James Okafor has been in this building for two hours and
         eleven minutes because of a decision Richard Frost made eleven
         years ago. I suggest you remember who put him in this chair
         before you decide how to respond to what just happened." """,
    "\"You just crossed a line you cannot uncross. What happens next is yours.\"",
    "\"James needs a hospital. Make this mean something — let him go.\""
    )

    N("s17_maria_speaks",
"""[16:12 — Maria Santos takes the phone from Ghost. Her voice is steady.]

MARIA:  "Detective Reyes. My name is Maria Santos. I am choosing to
         speak to you right now, and Marcus — Ghost — he didn't ask
         me to. He told me I didn't have to."

She pauses.

MARIA:  "Everything he's told you is true. I signed transfer documents
         in 2019. I was twenty-two. They told me it was routine wealth
         management paperwork. I didn't know what I was signing until
         three years later when I found the account numbers in a filing
         cabinet I wasn't supposed to open."

Her voice doesn't waver.

MARIA:  "I went to Frost. He told me I had signed the documents willingly
         and that if I said anything, I would be named as a participant.
         I have two children. I said nothing. For three years I said nothing."

She hands the phone back. Ghost returns:

GHOST:  "She didn't have to say any of that." """,
    "\"Maria — do you want to leave right now? Your choice, right now.\"",
    "\"Ghost — you didn't plan for someone to choose to stay. How does that feel?\""
    )

    N("s18_frosts_deal",
"""[16:19 — Frost's concealed earpiece. His voice barely above a breath.]

FROST:  "Detective. Reyes. Listen to me carefully. I have a name.
         The cartel contact who initiated the laundering — not me,
         above me. A federal official. If I give you that name,
         you have the chain of custody to make a real case — the kind
         that doesn't need a confession at gunpoint in a hostage situation.
         Get your SWAT team in here and I will tell you everything."

Through your primary line, Ghost is speaking — something about Raymond's
last letter, which he has memorised. He doesn't know about the earpiece. Yet.

FROST:  "Reyes. One word. Say 'understood' and I know we have a deal.
         Your nephew is nine years old. You want him out of here.
         I want out of here. We both know how this ends if that man
         gets to finish what he started."

Your primary line: Ghost's voice continues, unhurried, precise.""",
    "Ignore Frost. Stay with Ghost. Refuse the back-channel deal.",
    "Say \"understood\" quietly. Activate the back channel with SWAT."
    )

    # ── ACT 5: POINT OF NO RETURN ─────────────────────────────────────

    N("s19_upload_begins",
"""[16:31 — A sound you don't recognise at first. Then Ghost's voice changes.]

GHOST:  "That's — that's the upload. It started."

Not triumphant. Not panicked. Something quieter than either.

GHOST:  "I missed the authentication window. Eleanor was — she was
         telling me something about my father. About the last time she
         saw him. I was listening and I... missed the window."

A pause. On his laptop: a progress bar. 0.3%. Climbing.

GHOST:  "I have an abort code. I can cancel it in the next eight minutes.
         After that the encryption changes and even I can't stop it."

Eight minutes. The data is already flowing to forty-seven inboxes.
Three senators. A federal judge. The Deputy Commissioner.

GHOST:  "I need you to tell me something honest, Detective. Not tactical.
         Not procedural. I need you to tell me — as a person — whether
         you think the truth deserves to come out." """,
    "\"Cancel it, Marcus. You can still control how this ends.\"",
    "\"Let it run. The truth was always the point. Let it run.\""
    )

    N("s20_federal_agents",
"""[16:38 — Black SUVs. Six of them. Not local. Federal plates.]

Ghost sees them from the window before you can explain.

GHOST:  "There they are. I wondered when they'd arrive — not to save
         the hostages. They don't care about the hostages. They're here
         because the upload has reached eleven percent and someone in
         Washington got an alert on their phone."

He sounds almost satisfied. Tired, but satisfied.

GHOST:  "Detective — I want you to know something. Before whatever
         happens next. I did not come here today thinking I would walk
         out. I made my peace with that a long time ago. Raymond didn't
         get to choose how his story ended. I wanted to choose mine."

His voice drops lower.

GHOST:  "But Eleanor is here. And I find that I am — less certain
         about things than I was at two o'clock this afternoon.
         Which is a strange thing to feel. At this particular moment." """,
    "\"Don't say that. You have Eleanor. You have a reason to walk out.\"",
    "\"Give me something to work with. Name your terms for ending this.\""
    )

    N("s21_federal_ultimatum",
"""[16:44 — A new voice on the line. Federal. Bureaucratic. Final.]

FED:    "This is Special Agent Renner, FBI Counterintelligence.
         Mr. Webb, you have until 17:00 hours to release all remaining
         hostages and surrender yourself. At 17:00 we will breach.
         We are not negotiating the data. We are not negotiating immunity.
         We are giving you sixteen minutes to make a decision."

The line goes silent. Renner is gone.

Ghost speaks, to you:

GHOST:  "I notice he didn't ask about the hostages. He asked about
         the data. In that order. Did you hear that?"

A pause.

GHOST:  "They will breach at 17:00 regardless of whether Tommy is
         still in this building. I want you to know that. Not as a
         threat. As intelligence. Your commander should know
         who he's actually working with today." """,
    "Fight for your channel. \"This is MY negotiation. Get Renner off this line.\"",
    "Let Renner handle it. Step back from the line."
    )

    N("s22_ghost_and_frost",
"""[16:51 — Ghost tells you he is going to speak to Frost. Privately.]

GHOST:  "I'm not going to hurt him. I want to be clear. I have a
         recorder. I'm going to ask him questions. The same questions
         I've been asking in my head for two years. And I am going
         to ask them calmly, and professionally, and he is going to
         answer them — because Richard Frost has spent eleven years
         being protected by institutions, and there are no institutions
         left in this room."

The line goes muffled. You hear Frost's voice — first defensive,
then explaining, then a long, fractured silence, then something
that might be crying. Ghost's questions come soft and methodical,
like water working through stone.

Eleven minutes. Then Ghost returns.

GHOST:  "He confirmed everything. The account. The cartel contact.
         The two politicians who were paid directly. He confirmed all
         of it. I have the recording."

His voice, when he says what comes next, is the quietest you've heard it.

GHOST:  "It's enough. Detective — I think it's enough." """,
    "\"Use the recording. Don't use the gun. Walk away from it.\"",
    "\"Marcus. It's enough. It's already enough. Let this be the end.\""
    )

    # ── ACT 6: ENDINGS ───────────────────────────────────────────────

    N("s23_last_group",
"""[16:57 — The door opens. Dr. Park, Maria, and Tommy walk out.]

Tommy runs to you. You hold him for three seconds — the longest three
seconds of your professional life — and then you hand him to a uniform
and you walk back to the line because Ghost is still inside.

GHOST:  "Frost is still here. We both knew he would be."

A pause.

GHOST:  "I have one more thing I need from you, Detective. Not official.
         Not procedural. Just — between you and me, as two people
         who have been talking honestly for the last three hours."

His voice is stripped of everything now. No performance. No strategy.

GHOST:  "Tell me that you believe me. Not that the evidence is
         compelling. Not that the case has merit. Tell me that you —
         Ava Reyes — believe that Raymond Webb deserved better than
         what happened to him."

The clock on the building reads 16:58. Two minutes to federal breach.""",
    "\"I believe you. I've believed you since you told me about that Tuesday morning.\"",
    "\"It doesn't matter what I believe. What matters is what comes next.\""
    )

    N("s24_the_choice",
"""[16:59 — One minute to breach. Ghost and Frost. You on the line.]

GHOST:  "Frost is at his desk. He's written and signed the statement.
         The recording is on a drive in my left pocket. The upload
         is at sixty-three percent — or complete, depending on what
         you told me eight minutes ago."

A pause.

GHOST:  "Here is where we are. I can walk out of this building. Or
         Frost can walk out of this building. I came here today
         believing only one of us would. I still believe that.
         But Eleanor asked me something, and I find I cannot
         stop thinking about it."

His voice drops to barely above a whisper.

GHOST:  "She asked me what my father would want. Not what he deserved.
         What he would want. Raymond Webb was the gentlest man I have
         ever known. He never once, in forty-one years, raised his
         voice in anger."

Fifty seconds to breach.

GHOST:  "What do you think he would want, Detective?" """,
    "\"He would want his son to walk out of that building alive.\"  [Trust path.]",
    "\"He would want justice. And justice is the recording in your pocket.\""
    )

    # ── ENDING NODES ─────────────────────────────────────────────────

    N("end_ghost_walks",
"""[17:00 — The door opens.]

Ghost walks out first. Hands up. Weapon on the floor inside.
Frost walks out behind him, the signed statement in his hands,
shaking so hard the paper rattles.

The federal agents move to take Ghost. You step in front of them.

You have a recorder too. You've been recording since 14:07.
Three hours and fifty-three minutes of the most documented
voluntary confession in the city's history.

Ghost looks at you as they cuff him.

GHOST:  "Thank you for not pretending."

Two weeks later: Maria Santos testifies. The recording is authenticated.
Three senators are named in federal indictments. The Deputy Commissioner
resigns. Richard Frost pleads guilty to eleven counts of financial fraud.

Ghost is charged. He serves eighteen months. Maria testifies for him.

The last image: Ghost at a grave. A Tuesday morning. Clear sky.
A man standing quietly in front of a stone that reads RAYMOND WEBB.
He doesn't say anything. He just stands there for a long time.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ENDING: GHOST WALKS
  "You told me this was never about surviving it.
   I'm glad you were wrong."
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
    "", "", ending=True
    )

    N("end_the_deal",
"""[17:01 — A negotiated exit. Not justice. A settlement.]

Ghost surrenders on condition: Frost testifies under federal immunity.
The recording is submitted as evidence. The upload is sealed pending review.

Frost testifies. He names one senator. The others are quietly moved
to different committees. The deputy commissioner takes early retirement.
Ghost goes to prison — five years, federal facility. James Okafor
loses partial use of his right arm. Tommy is safe.

Maria Santos returns to work at a different bank, in a different city.
She never speaks publicly about what happened. Neither does Eleanor Webb.

The truth is half out. It's not justice.
It's what truth looks like when institutions manage it.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ENDING: THE DEAL
  "Some things get fixed.
   Most things get managed."
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
    "", "", ending=True
    )

    N("end_the_breach",
"""[17:00 — They go in.]

Smoke. Shouting. Three flashbangs. The federal team is through the
third-floor window in forty seconds.

Richard Frost is found dead at his desk. Gunshot wound.
Whether it was Ghost or crossfire — the investigation runs for
eight months and reaches no conclusion.

The recording drive is not recovered.
The upload is stopped at thirty-one percent — enough to name
one senator but not enough for a federal case.
Ghost is not found.

Tommy is found in a supply closet on the second floor.
Unharmed. Sitting cross-legged. Reading a book about deep-sea fish.

He looks up when you open the door.
He says: "I found a good hiding spot."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  ENDING: THE BREACH
  "We recovered the weapon.
   We recovered the hostages.
   We recovered nothing else."
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━""",
    "", "", ending=True
    )

    return nodes


# ══════════════════════════════════════════════════════════════════════
#  TREE WIRING
# ══════════════════════════════════════════════════════════════════════

def build_tree(nodes: dict) -> StoryBinaryTree:
    tree = StoryBinaryTree()
    tree.root = nodes["s01_first_call"]

    # Act 1
    tree.insert_left ("s01_first_call",       nodes["s02a_open_channel"])
    tree.insert_right("s01_first_call",       nodes["s02b_authority_clash"])
    tree.insert_left ("s02a_open_channel",    nodes["s03_the_demand"])
    tree.insert_right("s02a_open_channel",    nodes["s03_the_demand"])
    tree.insert_left ("s02b_authority_clash", nodes["s03_the_demand"])
    tree.insert_right("s02b_authority_clash", nodes["s03_the_demand"])
    tree.insert_left ("s03_the_demand",       nodes["s04_calibration"])
    tree.insert_right("s03_the_demand",       nodes["s04_calibration"])

    # Act 2
    tree.insert_left ("s04_calibration",      nodes["s05_medical_emergency"])
    tree.insert_right("s04_calibration",      nodes["s05_medical_emergency"])
    tree.insert_left ("s05_medical_emergency",nodes["s06_james_bleeding"])
    tree.insert_right("s05_medical_emergency",nodes["s06_james_bleeding"])
    tree.insert_left ("s06_james_bleeding",   nodes["s07_dead_mans_switch"])
    tree.insert_right("s06_james_bleeding",   nodes["s07_dead_mans_switch"])
    tree.insert_left ("s07_dead_mans_switch", nodes["s08_sniper_moment"])
    tree.insert_right("s07_dead_mans_switch", nodes["s08_sniper_moment"])

    # Act 3
    tree.insert_left ("s08_sniper_moment",    nodes["s09_marias_secret"])
    tree.insert_right("s08_sniper_moment",    nodes["end_the_breach"])
    tree.insert_left ("s09_marias_secret",    nodes["s10_frost_calls"])
    tree.insert_right("s09_marias_secret",    nodes["s10_frost_calls"])
    tree.insert_left ("s10_frost_calls",      nodes["s11_ghost_gets_personal"])
    tree.insert_right("s10_frost_calls",      nodes["s11_ghost_gets_personal"])
    tree.insert_left ("s11_ghost_gets_personal", nodes["s12_eleanor"])
    tree.insert_right("s11_ghost_gets_personal", nodes["s12_eleanor"])
    tree.insert_left ("s12_eleanor",          nodes["s13_the_crack"])
    tree.insert_right("s12_eleanor",          nodes["s13_the_crack"])

    # Act 4
    tree.insert_left ("s13_the_crack",        nodes["s14_feed_goes_public"])
    tree.insert_right("s13_the_crack",        nodes["s14_feed_goes_public"])
    tree.insert_left ("s14_feed_goes_public", nodes["s15_deputy_commissioner"])
    tree.insert_right("s14_feed_goes_public", nodes["s15_deputy_commissioner"])
    tree.insert_left ("s15_deputy_commissioner", nodes["s16_second_shot"])
    tree.insert_right("s15_deputy_commissioner", nodes["s16_second_shot"])
    tree.insert_left ("s16_second_shot",      nodes["s17_maria_speaks"])
    tree.insert_right("s16_second_shot",      nodes["s17_maria_speaks"])
    tree.insert_left ("s17_maria_speaks",     nodes["s18_frosts_deal"])
    tree.insert_right("s17_maria_speaks",     nodes["s18_frosts_deal"])

    # Act 5
    tree.insert_left ("s18_frosts_deal",      nodes["s19_upload_begins"])
    tree.insert_right("s18_frosts_deal",      nodes["end_the_breach"])
    tree.insert_left ("s19_upload_begins",    nodes["s20_federal_agents"])
    tree.insert_right("s19_upload_begins",    nodes["s20_federal_agents"])
    tree.insert_left ("s20_federal_agents",   nodes["s21_federal_ultimatum"])
    tree.insert_right("s20_federal_agents",   nodes["s21_federal_ultimatum"])
    tree.insert_left ("s21_federal_ultimatum",nodes["s22_ghost_and_frost"])
    tree.insert_right("s21_federal_ultimatum",nodes["end_the_breach"])

    # Act 6
    tree.insert_left ("s22_ghost_and_frost",  nodes["s23_last_group"])
    tree.insert_right("s22_ghost_and_frost",  nodes["s23_last_group"])
    tree.insert_left ("s23_last_group",       nodes["s24_the_choice"])
    tree.insert_right("s23_last_group",       nodes["s24_the_choice"])
    tree.insert_left ("s24_the_choice",       nodes["end_ghost_walks"])
    tree.insert_right("s24_the_choice",       nodes["end_the_deal"])

    return tree


# ══════════════════════════════════════════════════════════════════════
#  GRAPH WIRING — trust deltas per choice
# ══════════════════════════════════════════════════════════════════════

def build_graph(nodes: dict) -> StoryGraph:
    graph = StoryGraph()

    edges = [
        # scene,                      to_scene,               label,                                    delta
        ("s01_first_call",        "s02a_open_channel",    "You have my full attention.",                +3),
        ("s01_first_call",        "s02b_authority_clash", "Release the child and we'll talk.",          -2),
        ("s02a_open_channel",     "s03_the_demand",       "I hear you. What do you need?",              +3),
        ("s02a_open_channel",     "s03_the_demand",       "I need documentation.",                      +1),
        ("s02b_authority_clash",  "s03_the_demand",       "Okay. I'm listening. Just talk.",            +2),
        ("s02b_authority_clash",  "s03_the_demand",       "Firing tells me you're scared.",             -3),
        ("s03_the_demand",        "s04_calibration",      "Give me time.",                              +2),
        ("s03_the_demand",        "s04_calibration",      "They'll never agree.",                       -1),
        ("s04_calibration",       "s05_medical_emergency","No. You planned this to the minute.",        +3),
        ("s04_calibration",       "s05_medical_emergency","Every person wants to go home.",             -2),
        ("s05_medical_emergency", "s06_james_bleeding",   "Done. What's the medication?",               +3),
        ("s05_medical_emergency", "s06_james_bleeding",   "Release someone first.",                     -3),
        ("s06_james_bleeding",    "s07_dead_mans_switch", "He was doing his job. Like you were.",       +3),
        ("s06_james_bleeding",    "s07_dead_mans_switch", "His blood is on your hands, Marcus.",        -2),
        ("s07_dead_mans_switch",  "s08_sniper_moment",    "How do I know that's real?",                 +1),
        ("s07_dead_mans_switch",  "s08_sniper_moment",    "Nobody wins if this goes wrong.",            +2),
        ("s08_sniper_moment",     "s09_marias_secret",    "Stand down. Absolutely not.",                +4),
        ("s08_sniper_moment",     "s09_marias_secret",    "Allow the shot.",                            -5),
        ("s09_marias_secret",     "s10_frost_calls",      "Her choice. Is she staying by will?",        +2),
        ("s09_marias_secret",     "s10_frost_calls",      "You put a civilian in your operation.",      -2),
        ("s10_frost_calls",       "s11_ghost_gets_personal","Verify Frost's claim. Transparency.",      +2),
        ("s10_frost_calls",       "s11_ghost_gets_personal","Ask Ghost what Frost told him.",            +3),
        ("s11_ghost_gets_personal","s12_eleanor",          "Don't bring my family into this.",          -1),
        ("s11_ghost_gets_personal","s12_eleanor",          "Tommy just finished his first chapter book.",+4),
        ("s12_eleanor",           "s13_the_crack",         "Marcus. Look at her. Talk to me.",          +2),
        ("s12_eleanor",           "s13_the_crack",         "Say nothing. Give him the silence.",        +3),
        ("s13_the_crack",         "s14_feed_goes_public",  "You still have limits. That matters.",      +4),
        ("s13_the_crack",         "s14_feed_goes_public",  "Let her go. Prove it.",                     +3),
        ("s14_feed_goes_public",  "s15_deputy_commissioner","Pulling it now. Eight minutes.",           +3),
        ("s14_feed_goes_public",  "s15_deputy_commissioner","Doesn't change what's between us.",        +1),
        ("s15_deputy_commissioner","s16_second_shot",      "Tell him the truth about the files.",       +4),
        ("s15_deputy_commissioner","s16_second_shot",      "Deny it. Stay professional.",               -3),
        ("s16_second_shot",       "s17_maria_speaks",      "You crossed a line. That's yours.",         +1),
        ("s16_second_shot",       "s17_maria_speaks",      "Let him go. Make it mean something.",       +3),
        ("s17_maria_speaks",      "s18_frosts_deal",       "Maria — do you want to leave?",             +2),
        ("s17_maria_speaks",      "s18_frosts_deal",       "You didn't plan for someone to stay.",      +3),
        ("s18_frosts_deal",       "s19_upload_begins",     "Ignore Frost. Stay with Ghost.",            +3),
        ("s18_frosts_deal",       "s19_upload_begins",     "Say 'understood'. Activate SWAT.",          -4),
        ("s19_upload_begins",     "s20_federal_agents",    "Cancel it. You can still control this.",    +1),
        ("s19_upload_begins",     "s20_federal_agents",    "Let it run. Truth was always the point.",   +4),
        ("s20_federal_agents",    "s21_federal_ultimatum", "You have Eleanor. Walk out.",               +3),
        ("s20_federal_agents",    "s21_federal_ultimatum", "Name your terms for ending this.",          +2),
        ("s21_federal_ultimatum", "s22_ghost_and_frost",   "This is MY negotiation. Get Renner off.",   +3),
        ("s21_federal_ultimatum", "s22_ghost_and_frost",   "Let Renner handle it.",                     -3),
        ("s22_ghost_and_frost",   "s23_last_group",        "Use the recording. Not the gun.",           +2),
        ("s22_ghost_and_frost",   "s23_last_group",        "It's enough. It's already enough.",         +5),
        ("s23_last_group",        "s24_the_choice",        "I believe you. I have since Scene 7.",      +4),
        ("s23_last_group",        "s24_the_choice",        "Doesn't matter what I believe.",            -1),
        ("s24_the_choice",        "end_ghost_walks",       "He'd want his son to walk out alive.",      +3),
        ("s24_the_choice",        "end_the_deal",          "Justice is the recording in your pocket.",  +1),
    ]

    for from_s, to_s, label, delta in edges:
        graph.add_edge(from_s, to_s, label, delta)

    # Breach ending reachable from multiple failure points
    graph.add_scene("end_the_breach")
    graph.add_edge("s08_sniper_moment",  "end_the_breach", "Allow the shot — sniper fires.",  -5)
    graph.add_edge("s18_frosts_deal",    "end_the_breach", "Activate SWAT back-channel.",     -4)
    graph.add_edge("s21_federal_ultimatum","end_the_breach","Let Renner handle it.",           -3)

    return graph


# ══════════════════════════════════════════════════════════════════════
#  PUBLIC BUILD FUNCTION
# ══════════════════════════════════════════════════════════════════════

def build_story() -> dict:
    """Wire all 4 DSA structures and return them ready for the engine."""
    nodes    = _all_nodes()
    tree     = build_tree(nodes)
    graph    = build_graph(nodes)
    hostages = build_hostage_chain()
    stack    = DecisionStack()

    return {
        "tree":     tree,
        "graph":    graph,
        "hostages": hostages,
        "stack":    stack,
        "nodes":    nodes,
    }
