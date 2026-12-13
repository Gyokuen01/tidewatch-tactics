# Tidewatch Tactics — Hold the Lighthouse Reef

[![make.fun](https://make.fun/badge/best-turn-based-tactics-game-20261213-1600.svg)](https://make.fun/bounty/best-turn-based-tactics-game-20261213-1600)
[![rank](https://make.fun/badge/best-turn-based-tactics-game-20261213-1600/Gyokuen01/tidewatch-tactics/rank.svg)](https://make.fun/bounty/best-turn-based-tactics-game-20261213-1600)
[![reward](https://make.fun/badge/best-turn-based-tactics-game-20261213-1600/Gyokuen01/tidewatch-tactics/reward.svg)](https://make.fun/bounty/best-turn-based-tactics-game-20261213-1600)

A turn-based tactics game built for the make.fun bounty
[best-turn-based-tactics-game-20261213-1600](https://make.fun/bounty/best-turn-based-tactics-game-20261213-1600).

Raiders are closing on the lighthouse reef. Command four keepers —
Captain Mara, Fenn the Archer, Old Bram, and Sella Tidecaller — across a
9×7 grid of grass, sand, reef, rock, and open water.

## How to play

Open `game/index.html` in any browser. No build step, no network.

- Click a blue keeper to select it; gold tiles show where it can move.
- Click a gold tile to move, then click a red raider outlined in red
  to attack it (each keeper acts once per round).
- Water and rock block movement. Standing on reef grants +2 defense.
- Defenders counterattack at half strength when in range.
- Press **End Turn** and the raiders advance and strike back.
- Win by defeating all four raiders; lose if every keeper falls.

## Design

- Distinct roles: melee captain, long-range archer, tanky harpooner,
  mid-range tidecaller vs. raider, cutlass, bomber, and reef horror.
- Deterministic combat (no dice) so positioning is the whole game:
  reef cover, counterattack range, and focus fire decide fights.
- Enemy AI advances toward the nearest keeper and focuses the weakest
  keeper in range.
- HP bars, roster panel, and a full battle log keep every round readable.

## Files

- `game/index.html` — the complete offline game.
- `main.ts` + `vendor/makefun-game.ts` — dossier builder for make.fun.
- `screenshots/` — start, mid-battle, and victory shots.
