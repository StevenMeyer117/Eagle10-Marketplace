import sys
import json
from datetime import datetime, timezone

if len(sys.argv) < 5:
    raise Exception("Invalid arguments")

branch_name = sys.argv[1]
metric_category = sys.argv[2]
metric_name = sys.argv[3]
metric_value = sys.argv[4:]

if len(metric_value) == 1:
    metric_value = metric_value[0]

new_record = {
    "date_time": datetime.now(timezone.utc).isoformat(),
    "branch_name": branch_name,
    "metric_value": metric_value
}

try:
    # open metrics file
    data : dict = {}
    with open("./metrics/metrics.json", "r") as metrics_file:
        # append json to metric category & name
        data = json.load(metrics_file)

    if metric_category in data.keys():
        if metric_name in data[metric_category].keys():
            data[metric_category][metric_name].append(new_record)

    with open("./metrics/metrics.json", "w") as metrics_file:
        # add to JSON
        json.dump(data, metrics_file)

except Exception as e:
    print(e)