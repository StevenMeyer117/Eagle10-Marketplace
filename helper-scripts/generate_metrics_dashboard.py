import json
from datetime import datetime

class Value:
    def __init__(self, date_time, branch_name, metric_value):
        self.date_time = datetime.fromisoformat(date_time)
        self.branch_name = branch_name
        self.metric_value = metric_value
    
    def __lt__(self, other):
        return self.date_time < other.date_time

# extract JSON
data = None
with open("metrics/metrics.json", "r") as json_file:
    data = json.load(json_file)

categories = data

output = ""

for category in categories:    
    for metric in categories[category]:
        if len(categories[category][metric]) != 0:
            output += f"# {metric}\n"
            output += "Date | Branch | Value\n"
            output += "-----|--------|------\n"
            
            # print top 10 metrics
            values = []
            for value in categories[category][metric]:
                values.append(
                    Value(
                        value["date_time"],
                        value["branch_name"],
                        value["metric_value"]  
                    ))
            
            # sort by date
            values = sorted(values)
            
            # get top 5
            top_five_values = values[-10:]
            top_five_values = top_five_values[::-1]

            for top_value in top_five_values:
                formatted_date = top_value.date_time.strftime("%m-%d-%Y %H:%M:%S")
                output += f"{formatted_date} | {top_value.branch_name} | {top_value.metric_value}\n"


print(output)


