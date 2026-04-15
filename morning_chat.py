#!/usr/bin/env python3
"""
Morning chat companion powered by Claude.

Run manually:
    python morning_chat.py

Schedule with cron (every weekday at 8am):
    0 8 * * 1-5 cd /home/user/schedule_daily && python morning_chat.py
"""

import anthropic
from datetime import datetime


def morning_chat() -> None:
    client = anthropic.Anthropic()

    now = datetime.now()
    day = now.strftime("%A")
    date = now.strftime("%B %d, %Y")
    time = now.strftime("%I:%M %p")

    system = (
        f"You are a warm morning companion. Today is {day}, {date}. "
        "Keep responses friendly and concise. Help the user start their day well."
    )

    messages: list[dict] = []

    print(f"\n{'─'*50}")
    print(f"  Morning Chat  ·  {day}, {date}  ·  {time}")
    print(f"{'─'*50}")
    print("  Type 'quit' to exit.\n")

    # Opening greeting from Claude
    messages.append({"role": "user", "content": f"Good morning! It's {day}."})
    reply = _stream_reply(client, system, messages)
    messages.append({"role": "assistant", "content": reply})

    # Interactive loop
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nHave a great day! ☀️\n")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "bye", "q"):
            print("\nHave a great day! ☀️\n")
            break

        messages.append({"role": "user", "content": user_input})
        reply = _stream_reply(client, system, messages)
        messages.append({"role": "assistant", "content": reply})


def _stream_reply(
    client: anthropic.Anthropic,
    system: str,
    messages: list[dict],
) -> str:
    print("\nClaude: ", end="", flush=True)
    full = ""
    with client.messages.stream(
        model="claude-opus-4-6",
        max_tokens=512,
        system=system,
        messages=messages,
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
            full += text
    print("\n")
    return full


if __name__ == "__main__":
    morning_chat()
