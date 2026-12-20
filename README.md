# Security analytics | Shaun Dewsbury

Four small reproductions of lab and course workflows. All records, counts and identifiers here are fictional. The examples show the reasoning behind a decision without distributing original event logs, scanner exports or student records.

| Question | Example | Sample result |
| --- | --- | --- |
| Which successful sign-in deserves review? | [Windows triage](windows-triage/) | One sign-in follows three failures |
| Did the patch resolve the finding? | [Scan comparison](patch-review/) | One finding needs another scan |
| Which host accounts for the spike? | [Splunk dashboard](security-monitoring/) | WS-02 has the most failures |
| Was demand unusually high? | [Canvas usage](canvas-demand/) | Reading Day is 20% above the comparison median |

Run the examples from this directory with Python 3.10 or newer. Only the dashboard requires Splunk.

```sh
python windows-triage/triage.py
python patch-review/compare.py
python canvas-demand/demand.py
python -m unittest discover -s tests -v
```

Each script reads the CSV beside it. The tests use the same functions as the command line. No network connections or credentials are required.
