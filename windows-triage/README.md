# A successful login after repeated failures

Run `python triage.py` here. The sample uses simplified Windows Security events (4625 for failure and 4624 for success). Use UTC timestamps at second precision and preserve event order within each second.

The five-minute window includes its left boundary. A success resets history for that account, host and source, which keeps the second success at 08:04:30 from creating a duplicate alert.

## Triage note

At 08:03 UTC, alex signed in to WS-02 from 192.0.2.8 after three failures. The activity on WS-01 is unrelated. Disposition: pending verification.

A password typo fits this sequence. Check the logon type and whether the source is expected, then review Sysmon process creation around the sign-in using the host and logon ID if available. Escalate if the account owner denies the login or follow-on activity is unexplained. This export has no process telemetry, so it cannot establish what ran.
