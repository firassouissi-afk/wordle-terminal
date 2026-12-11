# Wordle Terminal

A compact terminal word-guessing game. Try to identify a hidden five-letter word in six guesses; each guess reports correct letters and positions.

## Features

- Six attempts per game
- Duplicate-letter-aware feedback
- ANSI color output on capable terminals
- Bundled sample word list

## Tech stack

Python 3.10+ standard library.

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py
```

Enter a five-letter word at each prompt. `G` means a correct position, `Y` means the letter occurs elsewhere, and `-` means it is absent.

Example feedback without terminal colors:

```text
Guess 1/6: crane
C:G R:G A:G N:G E:G
```

## How it works

Feedback is computed in two passes: exact-position matches are removed first, then remaining target-letter counts determine misplaced matches. This handles repeated letters correctly.

## Project structure

```text
02-wordle-terminal/
├── main.py
├── words.txt
└── tests/
    └── test_wordle.py
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add hard mode and a score history
- Load larger word lists from a user-provided file

## License (MIT)

See [LICENSE](LICENSE).
