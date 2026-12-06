$requiredTags = @('Owner', 'CostCenter', 'Environment')
$allowedEnvironments = @('dev', 'test', 'prod')

$resources = @(
    @{ Name = 'vm-web-01';  ResourceGroup = 'rg-web';  Tags = @{ Owner = 'alice'; CostCenter = '1001'; Environment = 'prod' } }
    @{ Name = 'st-logs-01'; ResourceGroup = 'rg-ops';  Tags = @{ owner = 'bob'; Environment = 'Prod' } }
    @{ Name = 'kv-app-01';  ResourceGroup = 'rg-web';  Tags = @{} }
    @{ Name = 'vm-test-02'; ResourceGroup = 'rg-test'; Tags = @{ Owner = 'carol'; CostCenter = '1002'; Environment = 'staging' } }
)

$report = foreach ($r in $resources) {
    $missing = $requiredTags | Where-Object { -not $r.Tags.ContainsKey($_) }
    $environment = $r.Tags['Environment']
    $badEnvironment = $environment -and ($environment -notin $allowedEnvironments)
    [PSCustomObject]@{
        Name           = $r.Name
        ResourceGroup  = $r.ResourceGroup
        Missing        = ($missing -join ', ')
        BadEnvironment = $badEnvironment
        Compliant      = (-not $missing) -and (-not $badEnvironment)
    }
}

$report | Where-Object { -not $_.Compliant } |
    Format-Table Name, ResourceGroup, Missing, BadEnvironment

$report | Group-Object ResourceGroup | ForEach-Object {
    $ok = @($_.Group | Where-Object Compliant).Count
    '{0}: {1} of {2} compliant' -f $_.Name, $ok, $_.Count
}
