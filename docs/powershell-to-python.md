| PowerShell | Python | What to watch for |
|:-----------|:-------|:------------------|
| $name = "Saw" | name = "Saw" | No $. Names use snake_case, not Verb-Noun. |
| @(1, 2, 3) | [1, 2, 3] | Lists grow in place with .append(); PowerShell's += copies the whole array. |
| @{ Name = "Saw" } | {"name": "Saw"} | Dict keys are case-sensitive: d["Name"] and d["name"] are different keys. |
| "Saw" -eq "saw" is $true | "Saw" == "saw" is False | Python string comparison is case-sensitive. Compare a.casefold() == b.casefold(). |
| -gt, -lt, -ne | >, <, != | |
| -like "dr*", -match | s.startswith("dr"), "dr" in s, re.search() | |
|  "Hello $name"| f"Hello {name}" | Plain quotes don't interpolate; you need the f. |
| $tools \| Where-Object { $_.Status -eq "In" } | [t for t in tools if t["status"] == "in"] | A comprehension builds a new list. |
| ForEach-Object | for t in tools: | Indentation is the block. No braces. |
| function Get-Tool { param($Id) ... } | def get_tool(tool_id): ... | |
| Every uncaptured value is output | Only return sends a value back | A function without return gives back None. A common surprise for PowerShell people. |
| try {} catch {} finally {} | try: ... except ValueError: ... finally: ... | Catch specific exceptions, never a bare except:. Errors always stop the code unless caught; there's no -ErrorAction. |
| Read-Host | input() | Always returns a string. |
| Write-Output, Write-Host | return, print() | |
| $null, $true, $false | None, True, False | Test for None with is None. |
| $env:TOOLSHED_OWNER | os.environ.get("TOOLSHED_OWNER") | |
| Invoke-Expression | eval(), exec() | Equally dangerous with user input. Never use either on input. |
| "string".toupper() | "string".upper() | |
| "STRING".tolower() | "STRING".casefold() | casefold() is more reliable than lower() across Unicode texts |
