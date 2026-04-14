"""
story_data.py — World Builder
===============================
Constructs and returns all 4 DSA structures pre-loaded with story data.

  build_story() → {
      "tree":     StoryBinaryTree   (binary_tree.py)
      "graph":    StoryGraph        (directed_graph.py)
      "hostages": HostageChain      (linked_list.py)
      "stack":    DecisionStack     (stack.py)   ← starts empty
  }

No game logic lives here. Only data.
"""

from dsa_structures.binary_tree   import StoryBinaryTree, StoryNode
from dsa_structures.directed_graph import StoryGraph
from dsa_structures.linked_list   import HostageChain, Hostage
from dsa_structures.stack         import DecisionStack


# ------------------------------------------------------------------ #
#  Binary Tree — all StoryNodes                                        #
# ------------------------------------------------------------------ #

def _build_tree() -> StoryBinaryTree:

    # ── ACT 1 ────────────────────────────────────────────────────── #

    first_contact = StoryNode(
        scene_id    = "first_contact",
        description = (
            "The siege line crackles open.\n"
            "You can hear laboured breathing on the other end.\n"
            "Twenty-four people are zip-tied to the teller counters.\n"
            "Viktor — code name Ghost — robbed three banks before tonight.\n"
            "This time something went wrong and he knows it.\n"
            "He's waiting for you to speak first."
        ),
        ghost_dialogue = "'Say something. I'm running out of reasons not to hang up.'",
        choice_a = "Lead with empathy",
        choice_b = "Demand immediate surrender",
    )

    # ── ACT 2 ────────────────────────────────────────────────────── #

    empathy_open = StoryNode(
        scene_id    = "empathy_open",
        description = (
            "You tell him you're not here to win — you're here to listen.\n"
            "A long pause. The line doesn't go dead.\n"
            "Ghost's breathing slows by half a beat.\n"
            "Outside, the ETU commander signals his team to hold.\n"
            "You've bought sixty seconds.\n"
            "Use them carefully."
        ),
        ghost_dialogue = "'Nobody's listened to me in three years. Don't stop now.'",
        choice_a = "Ask what drove him to this",
        choice_b = "Offer food and water for the hostages",
    )

    demand_surrender = StoryNode(
        scene_id    = "demand_surrender",
        description = (
            "You cite protocol: weapons down, hands up, no immunity.\n"
            "Ghost laughs — short, humourless.\n"
            "A hostage screams somewhere behind him.\n"
            "The ETU commander's radio crackles: 'He fired into the ceiling.'\n"
            "Tension spikes through the building.\n"
            "You've lost the opening and you know it."
        ),
        ghost_dialogue = "'You people never change. Always the same speech.'",
        choice_a = "Apologise and recover",
        choice_b = "← [ENDING] SWAT breach authorised",
        is_ending = False,
    )

    apologise_recovery = StoryNode(
        scene_id    = "apologise_recovery",
        description = (
            "You admit the script was wrong. You should have led with a question.\n"
            "Ghost goes quiet for four full seconds.\n"
            "It's the longest silence of your career.\n"
            "Then: he doesn't hang up.\n"
            "The ETU commander lowers his binoculars.\n"
            "You're back in the room — barely."
        ),
        ghost_dialogue = "'That's the first honest thing anyone's said to me tonight.'",
        choice_a = "Lead with empathy now",
        choice_b = "Offer food and water instead",
    )

    # ── ACT 3 ────────────────────────────────────────────────────── #

    ask_motive = StoryNode(
        scene_id    = "ask_motive",
        description = (
            "You ask him simply: why this bank, why tonight?\n"
            "Ghost hesitates. Something shifts in his voice.\n"
            "He mentions a name — Caldwell. A VP at Meridian.\n"
            "The kind of name that doesn't appear in police files.\n"
            "Your earpiece crackles: intelligence is running it now.\n"
            "This isn't just a robbery."
        ),
        ghost_dialogue = "'Caldwell laundered the money that buried my brother. Three years I waited.'",
        choice_a = "Push him to expose the conspiracy publicly",
        choice_b = "Try to reason with him — justice through proper channels",
    )

    offer_supplies = StoryNode(
        scene_id    = "offer_supplies",
        description = (
            "You arrange water and protein bars through a side door.\n"
            "Ghost allows one hostage to carry them in.\n"
            "It's a small gesture. He notices it anyway.\n"
            "The ETU medic updates the board: civilian stress levels dropping.\n"
            "Ghost is watching the hostage return safely.\n"
            "He's not a monster. He's someone who ran out of options."
        ),
        ghost_dialogue = "'I didn't want anyone hurt. That was never the plan.'",
        choice_a = "Ask him to release Tommy — the injured hostage",
        choice_b = "Stay patient and keep talking",
    )

    stay_patient = StoryNode(
        scene_id    = "stay_patient",
        description = (
            "You resist the urge to push. You keep the line warm.\n"
            "Ghost starts filling the silence himself — small details.\n"
            "The name of his brother. The year of the fraud.\n"
            "Each word is trust being placed in your hands.\n"
            "The command post is quiet. Everyone's listening.\n"
            "This is the job."
        ),
        ghost_dialogue = "'His name was Daniel. He was 29 when they found him.'",
        choice_a = "Gently ask what drove him to this",
        choice_b = "Ask him to release Tommy first",
    )

    # ── ACT 4 ────────────────────────────────────────────────────── #

    expose_conspiracy = StoryNode(
        scene_id    = "expose_conspiracy",
        description = (
            "You tell Ghost there's a journalist outside — you can get him a live feed.\n"
            "Caldwell's name on the record. The whole story.\n"
            "Ghost goes very still on the line.\n"
            "You hear him exhale slowly, almost like relief.\n"
            "The command post is silent. Your supervisor shakes his head.\n"
            "You're off-script and everyone knows it."
        ),
        ghost_dialogue = "'If you're lying to me right now, I will know. And it will be the last thing you do.'",
        choice_a = "Negotiate his testimony in exchange for hostage release",
        choice_b = "← [ENDING] Trust broken — Ghost shuts down",
    )

    reason_with_ghost = StoryNode(
        scene_id    = "reason_with_ghost",
        description = (
            "You lay it out calmly: a lawyer, a hearing, a real case.\n"
            "Ghost listens. You can hear him pacing.\n"
            "He asks if you believe any of it actually works.\n"
            "You pause before answering — that pause does more than any speech.\n"
            "He's still on the line.\n"
            "He's thinking."
        ),
        ghost_dialogue = "'You paused. That means you're not sure either. At least you're honest.'",
        choice_a = "Ask him to release Tommy as a show of good faith",
        choice_b = "← [ENDING] Trust broken — he stops responding",
    )

    release_tommy = StoryNode(
        scene_id    = "release_tommy",
        description = (
            "Tommy Reyes — 67, diabetic, visibly distressed.\n"
            "Ghost walks him to the front door himself.\n"
            "The ETU medics are already running.\n"
            "Outside, a ripple of relief moves through the command post.\n"
            "Ghost returns to the phone without being asked.\n"
            "Something in him has shifted. This is the moment."
        ),
        ghost_dialogue = "'Don't make me regret that. Please.'",
        choice_a = "Ghost breaks down — move to resolution",
        choice_b = "SWAT misreads the movement — they breach",
    )

    trust_broken = StoryNode(
        scene_id    = "trust_broken",
        description = (
            "The line goes quiet. Not dead — quiet.\n"
            "Ghost has stopped speaking but hasn't hung up.\n"
            "The ETU commander reads it as a stalemate.\n"
            "Your supervisor slides you a note: 'last chance window.'\n"
            "You have one move left before the decision is taken out of your hands.\n"
            "Choose it carefully."
        ),
        ghost_dialogue = "'You had me. You had me and you pushed.'",
        choice_a = "Make one final personal appeal",
        choice_b = "← [ENDING] SWAT breach authorised",
    )

    # ── ACT 5 — Finale ───────────────────────────────────────────── #

    ghost_breaks_down = StoryNode(
        scene_id    = "ghost_breaks_down",
        description = (
            "Ghost goes completely silent for thirty seconds.\n"
            "When he speaks again his voice is different — smaller.\n"
            "He talks about Daniel without being prompted.\n"
            "The others inside can hear him. Some of the hostages start crying.\n"
            "He's not holding them prisoner anymore.\n"
            "He's just a grieving man in a room full of witnesses."
        ),
        ghost_dialogue = "'I don't know when I stopped knowing how to do this any other way.'",
        choice_a = "Ghost surrenders peacefully",
        choice_b = "",
    )

    negotiate_testimony = StoryNode(
        scene_id    = "negotiate_testimony",
        description = (
            "Ghost agrees to give full testimony against Caldwell.\n"
            "In exchange: the hostages walk out now, all of them.\n"
            "He does it in the right order — elderly first, then the rest.\n"
            "The command post watches the lobby cameras in silence.\n"
            "Twenty-four people step into the afternoon light.\n"
            "Ghost stays inside. Waiting. He kept his word."
        ),
        ghost_dialogue = "'Get Caldwell on record. That's all I ever wanted.'",
        choice_a = "Ghost surrenders peacefully",
        choice_b = "",
    )

    last_chance = StoryNode(
        scene_id    = "last_chance",
        description = (
            "You stop talking strategy. You speak to Viktor, not Ghost.\n"
            "You tell him Daniel would not have wanted this.\n"
            "The silence that follows is the longest of the night.\n"
            "Outside, snipers hold their breath.\n"
            "Inside, no one moves.\n"
            "The line crackles. Then: footsteps."
        ),
        ghost_dialogue = "'Don't say his name. Don't you dare say his name like that.'",
        choice_a = "Ghost surrenders — he walks to the door",
        choice_b = "He can't — Ghost is arrested on breach",
    )

    swat_interferes = StoryNode(
        scene_id    = "swat_interferes",
        description = (
            "The ETU commander reads the movement as aggression.\n"
            "Three-second breach window. He takes it.\n"
            "Flash-bang. Screaming. Then silence.\n"
            "Ghost is on the floor. Hands cuffed.\n"
            "No one was killed. That's what the report will say.\n"
            "You stare at the phone still in your hand."
        ),
        ghost_dialogue = "'I was walking to the door. I was walking to the door.'",
        choice_a = "",
        choice_b = "",
        is_ending = True,
    )

    # ── Endings ───────────────────────────────────────────────────── #

    ending_ghost_surrenders = StoryNode(
        scene_id    = "ending_ghost_surrenders",
        description = (
            "Ghost walks out with his hands raised.\n"
            "He chose it himself. No breach. No force.\n"
            "The hostages are already safe.\n"
            "Caldwell's name is on every news ticker by nightfall.\n"
            "You file your report. One line stands out:\n"
            "'Subject surrendered voluntarily after sustained empathic contact.'"
        ),
        ghost_dialogue = "'Tell them about Daniel. Make sure they spell his name right.'",
        is_ending = True,
    )

    ending_ghost_arrested = StoryNode(
        scene_id    = "ending_ghost_arrested",
        description = (
            "SWAT takes him down in the lobby.\n"
            "Controlled. Professional. By the book.\n"
            "Ghost doesn't resist. He looks almost relieved it's over.\n"
            "The hostages are safe. The case against Caldwell stalls.\n"
            "You sit in the car park for a long time after.\n"
            "Wondering what one more minute on the line might have done."
        ),
        ghost_dialogue = "'You were close. Closer than anyone's ever been.'",
        is_ending = True,
    )

    ending_swat_breach = StoryNode(
        scene_id    = "ending_swat_breach",
        description = (
            "The ETU commander calls the breach.\n"
            "It's fast. It's loud. It works — technically.\n"
            "All hostages recovered. Ghost is in cuffs.\n"
            "Two officers are treated for minor injuries.\n"
            "The debrief is brutal. The question everyone asks:\n"
            "'Was there another thirty seconds in it?'"
        ),
        ghost_dialogue = "'I knew it would end like this. I always knew.'",
        is_ending = True,
    )

    # ── Wire the binary tree ─────────────────────────────────────── #

    tree = StoryBinaryTree(root=first_contact)

    # ACT 1
    tree.insert_left( first_contact, empathy_open)
    tree.insert_right(first_contact, demand_surrender)

    # ACT 2
    tree.insert_left( empathy_open,      ask_motive)
    tree.insert_right(empathy_open,      offer_supplies)
    tree.insert_left( demand_surrender,  apologise_recovery)
    tree.insert_right(demand_surrender,  ending_swat_breach)
    tree.insert_left( apologise_recovery, empathy_open)
    tree.insert_right(apologise_recovery, offer_supplies)

    # ACT 3
    tree.insert_left( ask_motive,    expose_conspiracy)
    tree.insert_right(ask_motive,    reason_with_ghost)
    tree.insert_left( offer_supplies, release_tommy)
    tree.insert_right(offer_supplies, stay_patient)
    tree.insert_left( stay_patient,  ask_motive)
    tree.insert_right(stay_patient,  release_tommy)

    # ACT 4
    tree.insert_left( expose_conspiracy, negotiate_testimony)
    tree.insert_right(expose_conspiracy, trust_broken)
    tree.insert_left( reason_with_ghost, release_tommy)
    tree.insert_right(reason_with_ghost, trust_broken)
    tree.insert_left( release_tommy,     ghost_breaks_down)
    tree.insert_right(release_tommy,     swat_interferes)
    tree.insert_left( trust_broken,      last_chance)
    tree.insert_right(trust_broken,      ending_swat_breach)

    # ACT 5
    tree.insert_left( ghost_breaks_down,  ending_ghost_surrenders)
    tree.insert_left( negotiate_testimony, ending_ghost_surrenders)
    tree.insert_left( last_chance,        ending_ghost_surrenders)
    tree.insert_right(last_chance,        ending_ghost_arrested)

    return tree


# ------------------------------------------------------------------ #
#  Directed Graph — all scenes and edges                               #
# ------------------------------------------------------------------ #

def _build_graph() -> StoryGraph:
    graph = StoryGraph()

    # Register every scene
    scenes = [
        "first_contact", "empathy_open", "demand_surrender",
        "apologise_recovery", "ask_motive", "offer_supplies",
        "stay_patient", "expose_conspiracy", "reason_with_ghost",
        "release_tommy", "trust_broken", "ghost_breaks_down",
        "negotiate_testimony", "last_chance", "swat_interferes",
        "ending_ghost_surrenders", "ending_ghost_arrested", "ending_swat_breach",
    ]
    for s in scenes:
        graph.add_scene(s)

    # ACT 1
    graph.add_edge("first_contact", "empathy_open",      "Lead with empathy",             trust_change= 3)
    graph.add_edge("first_contact", "demand_surrender",  "Demand immediate surrender",    trust_change=-3)

    # ACT 2
    graph.add_edge("empathy_open",      "ask_motive",          "Ask what drove him here",       trust_change= 2)
    graph.add_edge("empathy_open",      "offer_supplies",      "Offer food and water",          trust_change= 2)
    graph.add_edge("demand_surrender",  "apologise_recovery",  "Apologise and recover",         trust_change= 1)
    graph.add_edge("demand_surrender",  "ending_swat_breach",  "SWAT breach authorised",        trust_change=-5)
    graph.add_edge("apologise_recovery","empathy_open",        "Lead with empathy now",         trust_change= 2)
    graph.add_edge("apologise_recovery","offer_supplies",      "Offer food and water instead",  trust_change= 2)

    # ACT 3
    graph.add_edge("ask_motive",    "expose_conspiracy",  "Push to expose conspiracy",     trust_change= 3)
    graph.add_edge("ask_motive",    "reason_with_ghost",  "Reason — proper channels",      trust_change= 2)
    graph.add_edge("offer_supplies","release_tommy",      "Ask to release Tommy",          trust_change= 3)
    graph.add_edge("offer_supplies","stay_patient",       "Stay patient, keep talking",    trust_change= 1)
    graph.add_edge("stay_patient",  "ask_motive",         "Ask what drove him here",       trust_change= 2)
    graph.add_edge("stay_patient",  "release_tommy",      "Ask to release Tommy",          trust_change= 3)

    # ACT 4
    graph.add_edge("expose_conspiracy", "negotiate_testimony", "Negotiate testimony",       trust_change= 4)
    graph.add_edge("expose_conspiracy", "trust_broken",        "Trust broken",              trust_change=-4)
    graph.add_edge("reason_with_ghost", "release_tommy",       "Release Tommy — good faith",trust_change= 3)
    graph.add_edge("reason_with_ghost", "trust_broken",        "He stops responding",       trust_change=-3)
    graph.add_edge("release_tommy",     "ghost_breaks_down",   "Ghost breaks down",         trust_change= 5)
    graph.add_edge("release_tommy",     "swat_interferes",     "SWAT misreads movement",    trust_change=-2)
    graph.add_edge("trust_broken",      "last_chance",         "One final personal appeal", trust_change= 2)
    graph.add_edge("trust_broken",      "ending_swat_breach",  "SWAT breach authorised",    trust_change=-5)

    # ACT 5
    graph.add_edge("ghost_breaks_down",   "ending_ghost_surrenders", "Ghost surrenders",    trust_change= 5)
    graph.add_edge("negotiate_testimony", "ending_ghost_surrenders", "Hostages freed first",trust_change= 5)
    graph.add_edge("last_chance",         "ending_ghost_surrenders", "He walks to the door",trust_change= 5)
    graph.add_edge("last_chance",         "ending_ghost_arrested",   "He can't — breach",   trust_change= 0)
    graph.add_edge("swat_interferes",     "ending_ghost_arrested",   "Arrest on breach",    trust_change=-2)

    return graph


# ------------------------------------------------------------------ #
#  Hostage Chain — 6 hostages                                          #
# ------------------------------------------------------------------ #

def _build_hostages() -> HostageChain:
    chain = HostageChain()
    chain.add_to_back(Hostage("Tommy Reyes",    67, "critical", "Diabetic. First priority for release."))
    chain.add_to_back(Hostage("Sarah Okafor",   34, "stable",   "Bank teller. Calm. Helping others."))
    chain.add_to_back(Hostage("Marcus Webb",    57, "injured",  "Chest pain. Needs medical attention."))
    chain.add_to_back(Hostage("Priya Nair",     22, "stable",   "Student. Quietly supporting others."))
    chain.add_to_back(Hostage("David Cho",      45, "stable",   "Merchant. Has a phone — undiscovered."))
    chain.add_to_back(Hostage("Elena Vasquez",  38, "injured",  "Wrist wound from glass. Stoic."))
    return chain


# ------------------------------------------------------------------ #
#  Public builder                                                      #
# ------------------------------------------------------------------ #

def build_story() -> dict:
    """
    Build and return all 4 DSA structures.

    Returns:
        {
            "tree":     StoryBinaryTree,
            "graph":    StoryGraph,
            "hostages": HostageChain,
            "stack":    DecisionStack,   # starts empty
        }
    """
    return {
        "tree":     _build_tree(),
        "graph":    _build_graph(),
        "hostages": _build_hostages(),
        "stack":    DecisionStack(),
    }
