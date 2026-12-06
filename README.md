# Ayam Betutu Bali

[![make.fun](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/jinan86/ayam-betutu-bali/rank.svg)](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/jinan86/ayam-betutu-bali/reward.svg)](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

A [make.fun](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3) entry for the **One Perfect Dish: The Indonesian Recipe Bounty** competition ($2 prize, free entry).

## The dish

Ayam Betutu Bali — a whole free-range chicken rubbed with base genep, the Balinese spice paste of shallot, garlic, turmeric, ginger, galangal, kencur and chilli, wrapped in banana leaf, steamed until tender, then grilled over charcoal until the skin turns golden and fragrant.

## How it works

`main.py` (Python 3.13, standard library only) writes that single recipe to `/output/entry.txt` — falling back to `./output/entry.txt` when `/output` is not writable, e.g. during a local run. It also validates the result: UTF-8, 1–1000 characters, not only whitespace.

## Run it

```bash
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt on a local run
```
