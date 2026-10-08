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

elif metric_name == "test_pass_rate":
    # extract JSON
    
    data : dict = None
    with open(file_path, "r") as json_file:
        data = json.load(json_file)
    
    summary : dict = data["report"]["summary"]
    passed = int(summary.get("passed", 0))
    failed = int(summary.get("failed", 0))
    num_tests = int(summary.get("num_tests", 0))
    
    if num_tests == 0:
        print("0.0")
    else:
        print(passed / num_tests)

elif metric_name == "robustness_failure_rate":
    data: dict = None
    with open(file_path, "r") as json_file:
        data = json.load(json_file)

    summary: dict = data["report"]["summary"]
    failed = int(summary.get("failed", 0))
    num_tests = int(summary.get("num_tests", 0))

    if num_tests == 0:
        print("0.0")
    else:
        print(failed / num_tests)

else:
    print("invalid metric name")