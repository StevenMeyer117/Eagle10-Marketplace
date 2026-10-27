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
    
    percentage_covered = data["totals"]["percent_covered"]
    percentage_covered = round(percentage_covered, 2)
    print(percentage_covered)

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
        pass_rate = passed / num_tests * 100
        pass_rate = round(pass_rate, 2)
        print(pass_rate)

elif metric_name == "median_response_time":
    data: dict = None
    with open(file_path, "r") as json_file:
        data = json.load(json_file)

    median_response_time = float(data["median_response_time_ms"])
    print(f"{median_response_time:.3f}")

elif metric_name == "cyclomatic_complexity":
    data: dict = None
    with open(file_path, "r") as json_file:
        data = json.load(json_file)

    complexities = []

    for blocks in data.values():
        for block in blocks:
            complexities.append(block["complexity"])

    if not complexities:
        print("0.0")
    else:
        average_complexity = sum(complexities) / len(complexities)
        average_complexity = round(average_complexity, 2)
        print(average_complexity)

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
