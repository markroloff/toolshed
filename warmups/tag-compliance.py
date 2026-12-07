# The original PS script includes mis-cased tag keys like 'owner' instead of 'Owner' and does not
# flag an issue here becasue PS's comparison's are default case-insensitive, whereas Python's are.
# This script will normalize all tag name comparisons using .casefold() because Azure treats tag
# names as case-insensitive. Tag values, however, are case sensitive. A mis-match in the environment
# tag value casing will be flagged. The original PS script does not account for this.

# run with uv run --with tabulate warmups/tag-compliance.py
from tabulate import tabulate

required_tags = ["Owner", "CostCenter", "Environment"]
allowed_environments = {"dev", "test", "prod"}

resources = [
    {
        "Name": "vm-web-01",
        "ResourceGroup": "rg-web",
        "Tags": {"Owner": "alice", "CostCenter": "1001", "environment": "prod"},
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
    tags = {k.casefold(): v for k, v in r["Tags"].items()}
    missing = [tag for tag in required_tags if tag.casefold() not in tags]
    environment = tags.get("environment")
    bad_environment = environment not in allowed_environments if environment else False
    report.append(
        {
            "Name": r["Name"],
            "ResourceGroup": r["ResourceGroup"],
            "Missing": ", ".join(missing),
            "BadEnvironment": bad_environment,
            "Compliant": not missing and not bad_environment,
        }
    )

nc_report = [r for r in report if not r["Compliant"]]
filtered_nc_report = [{k: v for k, v in r.items() if k != "Compliant"} for r in nc_report]

print(tabulate(filtered_nc_report, headers="keys", tablefmt="grid"))

groups = {}
for r in report:
    groups.setdefault(r["ResourceGroup"], []).append(r)

for g in groups:
    ok = len([r for r in groups[g] if r["Compliant"]])
    total = len(groups[g])
    print(f"{g}: {ok} of {total} compliant")
