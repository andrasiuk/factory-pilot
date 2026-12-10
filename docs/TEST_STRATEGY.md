# Test strategy

Historical local rehearsal record. Status and integration limitations below
apply to that stage; see [current verification status](../README.md#verification)
and [ENG-2](https://linear.app/aliaksei-andrasiuk/issue/ENG-2) for live acceptance.

Python 3.11+ standard library. Run `python3 scripts/check.py` and `python3 -m unittest discover -s tests -v`.

Map AC-1 through AC-12 in BUSINESS_REQUIREMENTS.md to unit/subprocess cases. Independently run the deliberately wrong expectation outside normal tests and capture nonzero status. Normal suite must then pass unchanged. Reviewer and QA report exact head commit and worker. Remote CI and live Linear checks remain pending.
