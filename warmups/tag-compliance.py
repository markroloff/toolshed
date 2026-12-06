# The original PS script includes mis-cased tag keys like 'owner' instead of 'Owner' and does not
# flag an issue here becasue PS's comparison's are default case-insensitive, whereas Python's are.
# This script will normalize all tag name comparisons using .casefold() because Azure treats tag
# names as case-insensitive. Tag values, however, are case sensitive. A mis-match in the environment
# tag value casing will be flagged. The original PS script does not account for this.

# run with uv run --with tabulate tag-compliance.py
from tabulate import tabulate

requiredTags = ["Owner", "CostCenter", "Environment"]
allowedEnvironments = ["dev", "test", "prod"]

resources = [
    {
        "Name": "vm-web-01",
        "ResourceGroup": "rg-web",
        "Tags": {"Owner": "alice", "CostCenter": "1001", "Environment": "prod"},
    },
    {
        "Name": "st-logs-01",
        "ResourceGroup": "rg-ops",
        "Tags": {"owner": "bob", "Environment": "Prod"},
    },
    {"Name": "kv-app-01", "ResourceGroup": "rg-web", "Tags": {}},
    {
        "Name": "vm-test-02",
        "ResourceGroup": "rg-test",
        "Tags": {"Owner": "carol", "CostCenter": "1002", "Environment": "staging"},
    },
]

report = []
for r in resources:
    missing = [
        tag for tag in requiredTags if tag.casefold() not in [t.casefold() for t in r["Tags"]]
    ]
    environment = r["Tags"].get("Environment")
    badEnvironment = environment not in allowedEnvironments if environment else False
    report.append(
        {
            "Name": r["Name"],
            "ResourceGroup": r["ResourceGroup"],
            "Missing": ", ".join(missing),
            "BadEnvironment": badEnvironment,
            "Compliant": not missing and not badEnvironment,
        }
    )

nc_report = [r for r in report if not r["Compliant"]]
filtered_nc_report = [{k: v for k, v in r.items() if k != "Compliant"} for r in nc_report]

print(tabulate(filtered_nc_report, headers="keys", tablefmt="grid"))

grouped_report = {
    g["ResourceGroup"]: [r for r in report if r["ResourceGroup"] == g["ResourceGroup"]]
    for g in report
}

for g in grouped_report:
    ok = len([r for r in grouped_report[g] if r["Compliant"]])
    total = len(grouped_report[g])
    print(f"{g}: {ok} of {total} compliant")
