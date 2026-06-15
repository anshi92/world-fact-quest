"""World Fact Quest: a small geography guessing game for the terminal."""

from __future__ import annotations

import json
import random
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "places.json"
PLACE_MATCH_THRESHOLD = 0.72


def normalize(text: str) -> str:
    """Make user answers easier to compare without being too strict."""
    return re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()


def similarity(left: str, right: str) -> float:
    return SequenceMatcher(None, normalize(left), normalize(right)).ratio()


def load_places() -> list[dict]:
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def pick_stage_places(places: list[dict], stage: int, count: int = 3) -> list[dict]:
    choices = [place for place in places if place["stage"] == stage]
    random.shuffle(choices)
    return choices[:count]


def ask(prompt: str) -> str:
    return input(prompt).strip()


def place_is_correct(answer: str, place: dict) -> bool:
    accepted = [place["name"], *place.get("aliases", [])]
    return any(similarity(answer, option) >= PLACE_MATCH_THRESHOLD for option in accepted)


def fact_is_correct(answer: str, place: dict) -> bool:
    answer_text = normalize(answer)
    return any(keyword in answer_text for keyword in place["fact_keywords"])


def print_intro() -> None:
    print("\nWorld Fact Quest")
    print("=" * 16)
    print("Guess the mystery place, then name one rare fact about it.")
    print("Facts get more obscure as the stages go up.")
    print("Type 'hint' for a clue, or 'quit' to leave.\n")


def play_round(place: dict, round_number: int, total_rounds: int) -> bool:
    print(f"\nRound {round_number}/{total_rounds} - Stage {place['stage']}")
    print(f"Region clue: {place['region']}")
    print(f"Mystery clue: {place['clue']}")

    for attempt in range(1, 4):
        answer = ask(f"Place guess {attempt}/3: ")
        if normalize(answer) == "quit":
            raise KeyboardInterrupt
        if normalize(answer) == "hint":
            print(f"Extra hint: {place['hint']}")
            continue
        if place_is_correct(answer, place):
            print(f"Correct: {place['name']}!")
            break
        print("Not quite.")
    else:
        print(f"The place was {place['name']}.")
        print(f"Rare fact: {place['rare_fact']}")
        return False

    print("Now prove you know the place: name the rare fact.")
    print(f"Fact prompt: {place['fact_prompt']}")

    for attempt in range(1, 3):
        fact_answer = ask(f"Fact guess {attempt}/2: ")
        if normalize(fact_answer) == "quit":
            raise KeyboardInterrupt
        if normalize(fact_answer) == "hint":
            print(f"Fact hint: {place['fact_hint']}")
            continue
        if fact_is_correct(fact_answer, place):
            print("Fact accepted. You move forward.")
            return True
        print("That fact is not the one this round is looking for.")

    print(f"Rare fact: {place['rare_fact']}")
    return False


def build_game_path(places: list[dict]) -> list[dict]:
    game_path: list[dict] = []
    for stage in range(1, 6):
        game_path.extend(pick_stage_places(places, stage, count=1))
    return game_path


def main() -> int:
    random.seed()
    places = load_places()
    game_path = build_game_path(places)
    score = 0

    print_intro()

    try:
        for index, place in enumerate(game_path, start=1):
            if play_round(place, index, len(game_path)):
                score += 1
            else:
                print("The journey ends here. Replay for a new route.")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nThanks for playing.")
        return 0

    print(f"\nFinal score: {score}/{len(game_path)}")
    if score == len(game_path):
        print("You cleared every stage. That is properly impressive.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
