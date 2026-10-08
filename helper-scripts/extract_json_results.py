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

elif metric_name == "median_response_time":
    data: dict = None
    with open(file_path, "r") as json_file:
        data = json.load(json_file)

    median_response_time = float(data["median_response_time_ms"])
    print(f"{median_response_time:.3f}")

else:
    print("invalid metric name")