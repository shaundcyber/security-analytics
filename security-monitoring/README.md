# Authentication activity in Splunk

Use the synthetic [events.csv](../windows-triage/events.csv) from the triage example. In Splunk, upload it as a lookup table named `lab_auth.csv` in the same app where you create a Classic Simple XML dashboard. Paste [dashboard.xml](dashboard.xml) into the source editor.

The dashboard reads the whole lookup. No index, time picker or live event source is needed. Run [failures.spl](failures.spl) separately to check the first panel.

| Host | Failures | Successful sign-ins |
| --- | ---: | ---: |
| WS-02 | 3 | 2 |
| WS-01 | 1 | 1 |

The second panel breaks failures down by user and source. A volume spike helps pick a host for review. Use the timestamped triage script to check event order, which the totals discard. If the panels are empty, verify the lookup filename, permissions and header row.
