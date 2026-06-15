# World Fact Quest

A small Python terminal game for a GitHub showcase. Players guess a mystery place from clues, then must name a lesser-known fact about that place to unlock the next stage.

## Game Idea

Each run creates a five-stage route around the world. The place clues start approachable, but the fact checks become more obscure in later stages.

Examples of places in the data set:

- Socotra
- Derinkuyu
- Nan Madol
- Lencois Maranhenses
- Surtsey

## Run Locally

You only need Python 3.10 or newer.

```bash
python world_fact_quest.py
```

On Windows PowerShell:

```powershell
python .\world_fact_quest.py
```

## How to Play

- Guess the place from the region and clue.
- Type `hint` if you want an extra hint.
- After guessing the place, answer the rare-fact prompt.
- Type `quit` to exit.

## Project Structure

```text
world-fact-quest/
  data/
    places.json
  world_fact_quest.py
  README.md
  .gitignore
  LICENSE
```

## Customize the Game

Add or edit entries in `data/places.json`.

Each place needs:

- `name`: the correct place name
- `aliases`: alternate accepted place names
- `region`: broad location clue
- `stage`: difficulty from 1 to 5
- `clue` and `hint`: place guessing help
- `rare_fact`, `fact_prompt`, and `fact_hint`: the knowledge challenge
- `fact_keywords`: words accepted in the player's fact answer

## GitHub Showcase Tips

Good additions for a stronger portfolio version:

- Add a screenshot or animated terminal GIF.
- Add more places per stage.
- Add scoring streaks, badges, or a timed mode.
- Convert it later into a Flask or Pygame version with images.

## License

MIT
