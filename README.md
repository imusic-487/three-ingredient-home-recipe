# Three-Ingredient Home Recipe That Tastes Expensive

[![make.fun](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/imusic-487/three-ingredient-home-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/imusic-487/three-ingredient-home-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

Entry for the make.fun bounty [The 3-Ingredient Home Recipe That Tastes Expensive](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f).

## What it does

`main.py` writes a single line — one 3-ingredient home recipe that tastes
expensive — to `entry.txt`. The line names exactly three ingredients
(chicken thighs, butter, lemon) and one elevating trick (browning the
butter, lemon squeezed over at the end), and describes a result that
tastes like a fine-dining bistro plate.

## How to run it

```sh
python3 main.py
```

The program writes `entry.txt` into the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, or into an `output/` folder
next to the script when that variable is unset. The output is
deterministic: the same single line, 141 characters, every run. No
network access, no secrets, no files read outside this repository.
