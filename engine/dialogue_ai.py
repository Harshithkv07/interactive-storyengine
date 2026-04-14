"""
dialogue_ai.py — Ghost's AI-Powered Voice
==========================================
Wraps the Anthropic API to generate Ghost's dialogue.
Maintains full conversation history so Ghost remembers what was said.

Returns plain strings only. No rich formatting here.
"""

import os
import anthropic


FALLBACK = "Ghost goes silent. The line crackles. You can hear him breathing."


class GhostDialogue:
    """Stateful conversation wrapper around claude-sonnet-4-6."""

    def __init__(self) -> None:
        self._client  = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))
        self._history: list[dict] = []   # {"role": "user"|"assistant", "content": str}

    # ---------------------------------------------------------------- #
    #  Core                                                              #
    # ---------------------------------------------------------------- #

    def get_response(
        self,
        player_action:      str,
        current_scene:      str,
        trust_level:        int,
        hostages_remaining: int,
    ) -> str:
        """
        Send the player's action to Claude and return Ghost's reply.
        Appends both turns to history so the model retains memory.
        """
        system_prompt = (
            f"You are Ghost (Marcus Webb), a desperate ex-soldier holding 6 hostages "
            f"in Meridian City Bank. Corrupt manager Richard Frost laundered your "
            f"father's life savings — he died broke. You are NOT a killer, but you "
            f"are broken, cornered, and out of options. "
            f"Your trust level with the negotiator is {trust_level}/15. "
            f"Hostages remaining: {hostages_remaining}. "
            f"Current scene: {current_scene}. "
            f"Respond in 2–3 sentences only. Stay in character. "
            f"Be raw, emotional, and reactive to what the negotiator just did. "
            f"Never break character. Never explain yourself like a narrator."
        )

        # Append the player's message as the next user turn
        self._history.append({"role": "user", "content": player_action})

        try:
            response = self._client.messages.create(
                model      = "claude-sonnet-4-6",
                max_tokens = 150,
                system     = system_prompt,
                messages   = self._history,
            )
            reply = response.content[0].text.strip()

        except Exception:
            reply = FALLBACK

        # Append Ghost's reply as the assistant turn
        self._history.append({"role": "assistant", "content": reply})

        return reply

    def reset(self) -> None:
        """Clear conversation history — call between game sessions."""
        self._history.clear()
