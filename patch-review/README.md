# Patch review

Run `python compare.py` here. This is an offline comparison of simplified exports. LAB codes stand in for scanner checks. Scores are illustrative.

| Check | Decision |
| --- | --- |
| LAB-001 | No longer detected on web-01. Confirm the installed version against the change record. |
| LAB-003 | Keep open. The database host had incomplete follow-up coverage. |
| LAB-004 | Newly observed. Check whether the service or scan policy changed. |
| LAB-002 | Still present on port 80. Review the attempted fix. |

The key includes the port so a patch on one service cannot clear the same finding on another. Mark coverage complete only when the same relevant checks ran successfully with equivalent credentials. A score orders the report. Exposure and business impact still matter when scheduling work.
