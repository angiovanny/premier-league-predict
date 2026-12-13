from collections.abc import Iterable


def _get_team_statistics(
    matches: Iterable[dict],
    team: str,
) -> dict[str, int]:
    statistics = {
        "home_victories": 0,
        "away_victories": 0,
        "losses": 0,
        "draws": 0,
        "goals_for": 0,
        "goals_against": 0,
    }

    for game in matches:
        is_home = game["HomeTeam"] == team
        is_away = game["AwayTeam"] == team

        if not is_home and not is_away:
            continue

        if is_home:
            statistics["goals_for"] += game["FTHG"]
            statistics["goals_against"] += game["FTAG"]
        else:
            statistics["goals_for"] += game["FTAG"]
            statistics["goals_against"] += game["FTHG"]

        match game["FTR"]:
            case "H":
                if is_home:
                    statistics["home_victories"] += 1
                else:
                    statistics["losses"] += 1

            case "A":
                if is_home:
                    statistics["losses"] += 1
                else:
                    statistics["away_victories"] += 1

            case "D":
                statistics["draws"] += 1

    return statistics


def count_team_victories(matches: Iterable[dict], team: str) -> int:
    statistics = _get_team_statistics(matches, team)

    return statistics["away_victories"] + statistics["home_victories"]


def count_team_home_victories(
    matches: Iterable[dict],
    team: str,
) -> int:
    return _get_team_statistics(matches, team)["home_victories"]


def count_team_away_victories(
    matches: Iterable[dict],
    team: str,
) -> int:
    return _get_team_statistics(matches, team)["away_victories"]


def count_team_draws(
    matches: Iterable[dict],
    team: str,
) -> int:
    return _get_team_statistics(matches, team)["draws"]


def count_team_losses(
    matches: Iterable[dict],
    team: str,
) -> int:
    return _get_team_statistics(matches, team)["losses"]


def count_team_goals_for(
    matches: Iterable[dict],
    team: str,
) -> int:
    return _get_team_statistics(matches, team)["goals_for"]


def count_team_goals_against(
    matches: Iterable[dict],
    team: str,
) -> int:
    return _get_team_statistics(matches, team)["goals_against"]
