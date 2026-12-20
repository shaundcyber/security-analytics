# Reading Day and Canvas usage

Run `python demand.py` in this folder. These invented counts illustrate the comparison method. They say nothing about actual university traffic.

Each row represents a disjoint batch of logins in campus local time. The two May 7 batches add to 1,212. The four earlier Thursdays have a median of 1,010. Including Saturday would lower the baseline, so the script matches weekdays before calculating the median.

The 20% difference measures sign-ins. A single person may retry several times, and an interruption could suppress successful logins. Assessing impact would require more detail, such as hourly availability, failed attempts and privacy-preserving counts of distinct users.
