# CLI CHESS V1.0

A CLI based chess game written in Python from scratch. The game has core rules and has a playable UI with Unicode chess pieces.

<img width="400" height="356" alt="Screencast_20260705_150337 (1)" src="https://github.com/user-attachments/assets/5c34b2c3-54d1-490c-9496-8ffaf8786578" />

## Features

* Complete chess board
* Board rotation depending on the current player's turn
* Simple coordinate input (e.g. `e2 e4`)
* Legal move validation for all  pieces
* Check detection
* Checkmate detection
* Stalemate detection
* Castling
* Pawn promotion
* Insufficient mating material detection
* 75-move rule detection

## Planned Features

* En passant
* Bot opponents
  * Random bot
  * Greedy bot
* Additional UI improvements

## Requirements

* Python 3.10 or newer

## Running the Game

Clone the repository:

```bash
git clone https://github.com/AbdullaNG/CLI-CHESS.git
```

Navigate to the project directory:

```bash
cd CLI-CHESS
```

Run it:

```bash
python chess.py
```

## Controls

Moves are entered using coordinate notation:

```text
e2 e4
g1 f3
e1 g1
```

To exit the game:

```text
exit
```
