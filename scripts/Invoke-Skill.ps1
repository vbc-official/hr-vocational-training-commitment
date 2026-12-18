<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-vocational-training-commitment.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-vocational-training-commitment'
)

$ErrorActionPreference = 'Stop'
$SkillId = '066'
$SkillSlug = 'hr-vocational-training-commitment'
$RepoUrl = 'https://github.com/vbc-official/hr-vocational-training-commitment.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin khóa đào tạo'; Detail = 'Tên nghề/khóa học, cơ sở đào tạo, địa điểm, thời gian đào tạo (từ ngày đến ngày).' },
    @{ Field = 'Chi tiết chi phí đào tạo hợp lệ'; Detail = 'Học phí, tài liệu, chi phí đi lại, ăn ở, lương giảng viên/vật tư tiêu hao và các chứng từ, hóa đơn chứng minh.' },
    @{ Field = 'Thời gian cam kết làm việc sau đào tạo'; Detail = 'Số tháng hoặc số năm NLĐ cam kết tiếp tục làm việc cho doanh nghiệp sau khi hoàn thành khóa học.' },
    @{ Field = 'Công thức khấu trừ/hoàn trả'; Detail = 'Nguyên tắc tính hoàn trả toàn bộ hay giảm trừ theo tỷ lệ thời gian đã phục vụ (pro-rata).' }
)
$Checklist = @(
    'Mẫu Hợp đồng đào tạo nghề chuẩn Điều 62 BLLĐ 2019 (02 bản).',
    'Bảng kê chi phí đào tạo đính kèm hóa đơn chứng từ hợp lệ.',
    'Bảng tính số tiền hoàn trả theo tỷ lệ thời gian còn lại (Pro-rata Calculator).',
    'Biên bản đối chiếu và thỏa thuận hoàn trả chi phí đào tạo khi nghỉ việc.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn Hợp đồng đào tạo nghề và cam kết thời gian làm việc'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
