import sys
import json

file_path = ""
metric_name = ""
if len(sys.argv) >= 3:
    file_path = sys.argv[1]
    metric_name = sys.argv[2]

if metric_name == "code_coverage":
    # extract JSON
    data = None
    with open(file_path, "r") as json_file:
        data = json.load(json_file)
    
    print(data["totals"]["percent_covered"])

else:
    print("invalid metric name")