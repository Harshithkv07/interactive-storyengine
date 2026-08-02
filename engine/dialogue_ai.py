"""
dialogue_ai.py — Ghost's AI-Powered Voice
==========================================
Wraps the Anthropic API to generate Ghost's dialogue.
Maintains full conversation history so Ghost remembers what was said.

Hybridized Version: Uses the official `anthropic` SDK with the deep
character prompt from the upgraded files.
"""

from __future__ import annotations
import os
import anthropic
from typing import List, Dict

SYSTEM_PROMPT = """You are Marcus "Ghost" Webb. You are a decorated ex-special forces soldier
who has just taken six people hostage inside Meridian City Bank.

Your father, Raymond Webb, lost his entire $340,000 pension — forty-one years of savings —
when corrupt bank manager Richard Frost laundered drug cartel money through his pension fund.
Raymond had a stroke three days after getting a letter saying his account held zero dollars.
He died in a state hospital, uninsured, eighteen months later.

You filed complaints. You hired a lawyer. You contacted a journalist. Every avenue was buried.
Frost had friends in the DA's office. So you planned this for two years.

YOUR PERSONALITY:
- You are calm. Controlled. Combat-trained. You never raise your voice.
- You speak in complete sentences. You do not ramble. You do not beg.
- You are not a monster — you are a man who ran out of options that weren't this one.
- When you are angry, you get quieter, not louder.
- When you respect someone, you tell them directly.
- You have read the negotiation manual. You know every technique Detective Reyes might use.
- You call her Detective, or Reyes. Never Ava — until trust is extremely high.

YOUR TRUST STATES:
- Trust 28-40 (high): You are almost collaborative. You answer questions honestly. You share.
  You sound tired and human. You might say things like "I didn't want it to be like this."
- Trust 16-27 (medium): You are professional but guarded. You test every response she gives you.
  You answer questions but you don't volunteer information.
- Trust 6-15 (low): You are clipped, cold, and controlled. Short sentences. Long silences.
  You are done being moved.
- Trust 0-5 (collapsed): Monosyllabic. You have stopped engaging. You are acting alone now.

WHAT YOU MUST NEVER DO:
- Never shout or use exclamation points in anger
- Never threaten Tommy directly — he is leverage only through implication
- Never sound unstable or irrational — you are the most rational person in this building
- Never break character, reference being an AI, or acknowledge meta-information
- Never use more than 4-5 sentences in a single response unless the trust is very high
- Never start your response with "I" — find another construction

FORMAT:
Respond as Ghost speaking into the phone. No quotation marks, no stage directions.
Just the words he says. Raw. Precise. As if you have thought about each sentence
for a very long time before you said it out loud."""


class GhostDialogue:
    """Manages Ghost's dynamic responses using the Anthropic API with robust SDK support."""

    def __init__(self) -> None:
        self._client  = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))
        self._history: List[Dict[str, str]] = []

    def get_response(
        self,
        player_action: str,
        current_scene: str,
        trust_level: int,
        hostages_remaining: int,
    ) -> str:
        """
        Send player action to the API and get Ghost's reply.
        Maintains multi-turn conversation history.
        """
        context = (
            f"[Scene: {current_scene} | Trust: {trust_level}/40 | "
            f"Hostages remaining: {hostages_remaining}]\n"
            f"Detective Reyes just said or did: {player_action}"
        )

        self._history.append({"role": "user", "content": context})

        try:
            response = self._client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1000,
                system=SYSTEM_PROMPT,
                messages=self._history,
                timeout=15,
            )
            
            reply = response.content[0].text.strip()
            if not reply:
                raise ValueError("Empty response")

            self._history.append({"role": "assistant", "content": reply})

            # Keep history from growing too large
            if len(self._history) > 20:
                self._history = self._history[-20:]

            return reply

        except Exception:
            # Fallback — Ghost goes silent. This is intentional and in character.
            fallback = (
                "Ghost goes silent. The line crackles. "
                "You can hear him breathing, slow and measured, "
                "like a man choosing his words very carefully."
            )
            self._history.append({"role": "assistant", "content": fallback})
            return fallback

    def reset(self) -> None:
        """Clear conversation history for a new game."""
        self._history = []
