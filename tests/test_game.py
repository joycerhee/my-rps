"""RPS-001 rule and request checks, using the real determine_winner function.

The nine unit cases copy the expected results table in SPEC.md literally.
The integration test fixes only the computer's random choice.
"""

# pytest injects fixtures by their function names; descriptive test names act
# as the test documentation. Keep all other Pylint diagnostics enabled.
# pylint: disable=redefined-outer-name,missing-function-docstring

import pytest

import app as web
from game import determine_winner


@pytest.fixture
def client():
    web.app.config.update(TESTING=True)
    return web.app.test_client()


@pytest.mark.unit
def test_rock_vs_rock_is_tie():
    assert determine_winner("rock", "rock") == "tie"


@pytest.mark.unit
def test_rock_vs_paper_is_lose():
    assert determine_winner("rock", "paper") == "lose"


@pytest.mark.unit
def test_rock_vs_scissors_is_win():
    assert determine_winner("rock", "scissors") == "win"


@pytest.mark.unit
def test_paper_vs_rock_is_win():
    assert determine_winner("paper", "rock") == "win"


@pytest.mark.unit
def test_paper_vs_paper_is_tie():
    assert determine_winner("paper", "paper") == "tie"


@pytest.mark.unit
def test_paper_vs_scissors_is_lose():
    assert determine_winner("paper", "scissors") == "lose"


@pytest.mark.unit
def test_scissors_vs_rock_is_lose():
    assert determine_winner("scissors", "rock") == "lose"


@pytest.mark.unit
def test_scissors_vs_paper_is_win():
    assert determine_winner("scissors", "paper") == "win"


@pytest.mark.unit
def test_scissors_vs_scissors_is_tie():
    assert determine_winner("scissors", "scissors") == "tie"


@pytest.mark.integration
def test_submitted_losing_round_uses_real_rules(client, monkeypatch):
    """A real POST shows both choices and the real rule's result (rock vs paper)."""
    monkeypatch.setattr(web.random, "choice", lambda _moves: "paper")
    response = client.post("/", data={"move": "rock"})
    page = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "You chose" in page and "Computer chose" in page
    assert "Rock" in page and "Paper" in page
    assert 'data-outcome="lose"' in page
    assert "Computer wins" in page
    assert "game rules not built yet" not in page


@pytest.mark.integration
def test_page_has_no_starter_notice_once_rules_exist(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"game rules not built yet" not in response.data


@pytest.mark.integration
def test_pencil_is_rejected_with_400_before_rules(client, monkeypatch):
    """The agreed unsupported move gets HTTP 400 and never reaches the rules."""

    def should_not_run(_player, _computer):
        pytest.fail("An unsupported move must not reach the rule function")

    monkeypatch.setattr(web.game, "determine_winner", should_not_run)
    response = client.post("/", data={"move": "pencil"})
    assert response.status_code == 400
    assert b"Choose Rock, Paper, or Scissors to play." in response.data
