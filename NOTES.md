# NOTES
- Broke: `pytest` could not even import `jobfeed` (no path config); 3 logic bugs behind the failing tests.
- Broke: `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3; freshers were dropped.
- Broke: `normalize_city` looked up aliases case-sensitively ("Bangalore", "PUNE"); `dedupe` compared raw case/city.
- Changed: `min_years` uses the first number; city alias lookup lower-cases; dedupe key is lower-cased + normalized city.
- Changed: added `pytest.ini` (pythonpath), `search()` in feed.py, Flask `GET /jobs?city=&q=` in app.py (+ optional `fresher_only`), extra tests in tests/test_search.py.
- Changed: `load()` default path is now relative to the file, not the working directory.
- Result: 325 posts -> 231 after dedupe -> 164 fresher posts. Existing tests untouched.
- Threw away: nothing deleted. Left URL tracking params (?utm_source) as-is; dedupe keys on company+title+city only.
- Not done: not deployed (no account access). Odd data like "Senior Software Engineer" + "Fresher" is kept because we filter on the experience field only.
