from datetime import date

from premier_league_predict.football_analysis import count_team_goals_against


def test_team_goals_against() -> None:
    matches = [
        {
            "Date": date(2025, 8, 16),
            "HomeTeam": "Liverpool",
            "AwayTeam": "Arsenal",
            "FTHG": 3,
            "FTAG": 1,
            "FTR": "H",
        },
        {
            "Date": date(2025, 8, 24),
            "HomeTeam": "Chelsea",
            "AwayTeam": "Liverpool",
            "FTHG": 2,
            "FTAG": 1,
            "FTR": "H",
        },
        {
            "Date": date(2025, 9, 10),
            "HomeTeam": "Liverpool",
            "AwayTeam": "Everton",
            "FTHG": 2,
            "FTAG": 2,
            "FTR": "D",
        },
        {
            "Date": date(2025, 9, 18),
            "HomeTeam": "Arsenal",
            "AwayTeam": "Chelsea",
            "FTHG": 4,
            "FTAG": 1,
            "FTR": "H",
        },
        {
            "Date": date(2025, 9, 26),
            "HomeTeam": "Bournemouth",
            "AwayTeam": "Liverpool",
            "FTHG": 0,
            "FTAG": 2,
            "FTR": "A",
        },
        {
            "Date": date(2025, 10, 3),
            "HomeTeam": "Liverpool",
            "AwayTeam": "Newcastle",
            "FTHG": 0,
            "FTAG": 1,
            "FTR": "A",
        },
    ]

    assert count_team_goals_against(matches, "Liverpool") == 6