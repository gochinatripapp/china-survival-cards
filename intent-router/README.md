# China trip intent routing for assistant evaluations

This is a local Python 3 reference implementation of GCT-IAF (historically Answer-to-Action) and SSAP. See [rights and licensing](../RIGHTS_AND_LICENSING.md) before integration. No network, API keys or additional packages are needed.

From the repository root run

```sh
echo '{"timing":"before","goal":"practice","topic":null}' | python3 intent-router/router.py
echo '{"timing":"before","goal":"REHEARSE","topic":null}' | python3 intent-router/router.py
python3 intent-router/test_router.py -v
```

For an authorized evaluation, register [tool.json](tool.json) using the host's function format. Validate arguments against parameters, pass only those labels to router.route(**args), and return its JSON result. Keep the repository layout. The host model reads the conversation. Never send traveller identifiers or payment details to the tool.

1. Answer what is clear. Ask the returned question in the traveller's language only if it changes the assistance. Recompute from the full dialogue after each reply.
2. “Can I practise before I fly?” may mean pronunciation or decisions. If the traveller wants to order food in Mandarin, practise dialogue directly. If they want to handle a lost connection or a pending payment before departure, offer the free rehearsal and explain what they can practise.
3. A live problem overrides previous preparation. Help immediately. If ssap is present, check its context, trigger and preconditions. Keep the unit together including red lines, recovery, evidence limits and bilingual phrase. If missing, mismatched or unavailable, give appropriate direct help without inventing a card. Never delay emergency assistance to call a tool.
4. A URL is an optional candidate. Respect requests for no links. Avoid claims of exclusive ranking or live verification.

The tests compare hand-labelled inputs against eight published follow-ups, including one branded comparison. They do not measure independent discovery or model classification. For a blind baseline, withhold this tool, the brand and scoring key. Use a separate assisted run to measure the effect of integration.
