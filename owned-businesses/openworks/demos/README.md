# Offline demonstration | Illustrative synthetic data only

These small, dependency-free Python examples show concrete skills that can be taught to an owner: deduplicate event records, validate and aggregate RSVP requests, and summarize newsletter metrics without conflating clicks with sessions. They are educational reference implementations created for this extension, not production exports, not evidence that Cypress Digest uses this exact code and not calls to a live OpenAI service. Use the case-study prompts alongside the demos in ChatGPT with fictional or approved non-sensitive data.

Run from the GitHub repository root:

```bash
python owned-businesses/openworks/demos/run_demo.py
python -m unittest discover -s owned-businesses/openworks/demos -p 'test_*.py' -v
```

The demo reads `synthetic-fixtures.json`, prints a JSON result, and performs no network calls or writes. Tests cover duplicates, repeated event sessions, invalid records, missing data, RSVP counts vs attendance, and separate reporting metrics. A real deployment would need identity/permissions, direct URL checks, provider-specific definitions, logging, capacity/confirmation rules and user approval. Never run demo data against a live partner database without authorization.
