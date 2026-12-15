# Rock, Paper, Scissors

## RPS-001: Play a round

**Purpose:** one person plays a quick round against the computer.

- Choose rock, paper, or scissors. The computer chooses one move for that round.
- Display both choices and the result: **You win!**, **Computer wins**, or **It’s a tie**.
- Choosing again starts an independent round. No score or saved history.
- Keep the supplied interface and server. Name/color changes can wait until the rules work.

### Expected results

Results are from the **player’s perspective**. `determine_winner(player, computer)` in `game.py` returns `win`, `lose`, or `tie`. Inputs are the lowercase moves below; the supplied server rejects other choices.

| Player | Computer | Expected return |
| --- | --- | --- |
| rock | rock | tie |
| rock | paper | lose |
| rock | scissors | win |
| paper | rock | win |
| paper | paper | tie |
| paper | scissors | lose |
| scissors | rock | lose |
| scissors | paper | win |
| scissors | scissors | tie |

### Agreed plan

**Prediction:** I choose Rock and the computer chooses Paper. I predicted **lose**, because the game's rules say paper beats rock (rock beats scissors, scissors beats paper), and the code has to follow those rules. This matches the expected results table above.

**Scope:** Implement `determine_winner(player, computer)` in `game.py` so it returns `win`, `lose`, or `tie` from the player's perspective for all nine matchups above. Keep the supplied page and server. One independent round only: no scoring, storage, accounts, new framework, or AI API.

**Positive case (valid losing round):** Rock vs Paper returns `lose`, and the page shows both choices and "Computer wins". A valid loss is correct behavior, so it is a positive case.

**Negative case (input the server should reject):** An unsupported move such as `pencil` (also the supplied `lizard` checks) or a missing move returns HTTP 400 with "Choose Rock, Paper, or Scissors to play." and never calls the rule function.

**Test plan:**
- Unit (`tests/test_game.py`): nine literal tests, one per row of the expected results table.
- Integration (`tests/test_game.py`): a real POST of Rock with only the computer's choice fixed to Paper shows both choices, `lose`, and "Computer wins"; a `pencil` POST returns HTTP 400. Reuse the supplied missing/unsupported-move tests in `tests/test_shell.py`.
- E2E (`tests/e2e/test_round.py`): real Chromium using the supplied `live_server`/`page` fixtures plays Rock vs Scissors (You win!), then plays again with Paper vs Scissors (Computer wins) to show replay starts a new round. Only the computer's choice is fixed; the real rules run.
- Run the full `.venv/bin/python check.py` (Black, Pylint, non-browser pytest, Chromium E2E) before review.

### Checks

Before coding, agree this small test plan with AI:

| Level | Cases and evidence |
| --- | --- |
| Unit — positive | All nine literal expected results above, including valid losses and ties. |
| Integration — positive | A submitted round uses the real rule function and displays both choices and the correct result. Fix the computer choice for the test. |
| Integration — negative | Reuse supplied missing/unsupported-move tests: HTTP 400 and a helpful explanation, without calling the rules. A crash is not the intended result. |
| E2E — positive | Add a real-browser round and replay in tests/e2e/test_round.py using the supplied live_server/page fixtures. Fix only the computer choice; use real rules and real HTTP. |

Use `unit`, `integration`, and `e2e` pytest markers. Run `.venv/bin/python check.py` for Black, Pylint, fast tests, and browser checks; then review the diff. Keep shared settings and meaningful assertions intact. The student still plays, inspects a rule and its test, and gives feedback. Browser automation does not establish every aspect of usability or application performance.

### Work record

- Issue: https://github.com/joycerhee/my-rps/issues/1
- Pull request: https://github.com/joycerhee/my-rps/pull/2
- CI run (Python checks, passed on commit 398f6ce): https://github.com/joycerhee/my-rps/actions/runs/49663663559
- Implementation: [game.py](game.py) — `determine_winner(player, computer)` returns `tie` for matching moves, `win` when the player's move beats the computer's (rock beats scissors, paper beats rock, scissors beats paper), otherwise `lose`. The supplied page and server ([app.py](app.py)) are unchanged.
- Tests:
  - [tests/test_game.py](tests/test_game.py) — nine literal `unit` tests, one per row of the expected results table; an `integration` test posting Rock with only the computer's choice fixed to Paper, using the real rules (both choices shown, `lose`, "Computer wins"); an `integration` test that the starter notice is gone; and an `integration` test that `pencil` returns HTTP 400 with "Choose Rock, Paper, or Scissors to play." without calling the rules. The supplied missing/`lizard` checks in [tests/test_shell.py](tests/test_shell.py) are reused unchanged.
  - [tests/e2e/test_round.py](tests/e2e/test_round.py) — `e2e` real Chromium round using the supplied `live_server`/`page` fixtures: Rock vs Scissors shows both choices and "You win!", then Paper vs Scissors replays as a new round showing "Computer wins". Only the computer's choice is fixed; the real rules run.
- Full local check (`.venv/bin/python check.py`, Python 3.12.14, macOS): Black PASS; Pylint PASS; non-browser pytest 25 passed; real Chromium pytest 6 passed; "All configured checks passed." The first run failed Black/Pylint only for missing final newlines in the three new/changed files; `.venv/bin/python -m black *.py tests` fixed them, with no tests or settings changed.
- One test and the mistake it catches: `test_rock_vs_paper_is_lose` asserts `determine_winner("rock", "paper") == "lose"`. If the rules were written wrong (for example backwards), it would return `win` or `tie` and this test would fail.
- Browser observation: I played several rounds at http://127.0.0.1:5050. One round: I chose Rock, the computer chose Scissors, and the page showed both choices and "You win!" — correct because rock beats scissors, the game rule the code follows. Choosing again started a new round each time. Tab moved between the move buttons and Enter played a round.
- Help received: Claude (AI coding assistant) helped plan, write the rules and tests, and explain check results; I made the prediction, reviewed the plan and tests, and played the game myself.
