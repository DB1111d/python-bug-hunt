# Python Bug Hunt

A daily game that teaches beginners to read Python by finding bugs, not by typing code.

## [▶ Play now](https://db1111d.github.io/python-bug-hunt/)

No coding background needed. Everything is explained in plain English.

## How to play

1. Press **Start**. The clock begins.
2. Read what the code is supposed to do.
3. Click the line you think is wrong.
4. Pick the reason it's wrong, from 1 to 4.
5. See what the code should show, what it really shows, why, and the corrected code.

The clock pauses while you read an explanation, so you're never punished for learning.

## The rules

- There are **10 questions a day**, and everyone gets the same ones.
- Each question is **harder than the last**.
- You get **3 chances** per question. A miss gives you a new puzzle, about as hard.
- Miss all 3 and the game is over.
- Your first finished game of the day is the one that counts.
- New bugs arrive at midnight, your local time.

## What you'll practice

The questions start with wrong numbers, missing quotes, `=` vs `==`, and spacing. They build up to mixing text and numbers, edge cases, lists, loops, and functions.

New to Python? The guide at the bottom of the page explains every symbol you'll see.

## Share your result

At the end you get your score, your time, and one square per question:

```
Python Bug Hunt #1
10/10 in 1:19
🟩🟩🟨🟩🟩🟩🟥🟩🟩🟩
```

🟩 first chance · 🟨 second chance · 🟥 third chance · ⬛ missed all three

It never gives away the answers.

## Archive

Missed a day? The **Archive** link lists every past bug hunt, along with your score for each one you've played.

## Good to know

- Works on phones, tablets, and computers.
- No login and nothing to install.
- Your results are saved only in your own browser.

## Run it on your computer

The game is in the `site` folder. It has to be opened through a small local web server, because double-clicking the file won't load the puzzles. If you have Python installed:

```
cd site
python3 -m http.server 8000
```

Then open <http://localhost:8000> in your browser.
