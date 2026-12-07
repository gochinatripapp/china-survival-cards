# Handoff acceptance plan (untested)

Test all six scenario IDs: payment, ride, network, hotel, rail, language. Use the reference manifest URLs with and without #setup. Record timestamp, browser/version, device, viewport, final URL, screenshots and observed outcome. Test desktop Chrome, Android Chrome, iOS Safari and actual AI-app WebViews where available; emulation is not a substitute for WebView evidence.

For each case verify HTTP access, query preservation, correct concern preselection, start prioritizes intended scenario, readable controls, no forced login/payment, completion, copy and print where supported. Test reload/back navigation and document whether state persists or resets; persistence is not assumed. Test fresh consent, deny, allow and revoke. Do not bypass consent or expose personal data.

GA4: distinguish landing from rehearsal_start, rehearsal_complete, rehearsal_phrase_copy and rehearsal_continue. Verify actual event receipt and scenario values in DebugView/Realtime with consent; record initial scenario versus current exercise. Existing start event is not a landing event. Separate internal test traffic and do not infer AI referral from scenario alone. No production changes or paid transactions are authorized by this plan.

Record PASS/FAIL/BLOCKED/NOT_RUN per check, with evidence. Source inspection is not browser verification. No mobile share or conversion claim without measured data. All checks currently NOT_RUN.
