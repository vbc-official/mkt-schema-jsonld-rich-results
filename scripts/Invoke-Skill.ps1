<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-schema-jsonld-rich-results.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-schema-jsonld-rich-results'
)

$ErrorActionPreference = 'Stop'
$SkillId = '154'
$SkillSlug = 'mkt-schema-jsonld-rich-results'
$RepoUrl = 'https://github.com/vbc-official/mkt-schema-jsonld-rich-results.git'

$RequiredInputs = @(
    @{ Field = 'Loại trang cần gắn Schema'; Detail = 'Trang chủ, Trang bài viết/Blog, Trang sản phẩm, Trang dịch vụ, Trang địa điểm (Local), Trang giới thiệu tác giả.' },
    @{ Field = 'Thông tin thực thể chính xác'; Detail = 'Tên doanh nghiệp, Logo URL, Hotline, Địa chỉ, Mạng xã hội (sameAs), thông tin tác giả, giá, tồn kho, đánh giá thật.' },
    @{ Field = 'Cách thức triển khai'; Detail = 'Gắn trực tiếp qua code (HTML/Next.js/React), plugin SEO (RankMath/Yoast) hoặc Google Tag Manager.' },
    @{ Field = 'Hiện trạng lỗi Schema (nếu có)'; Detail = 'Ảnh chụp hoặc thông báo lỗi từ Google Rich Results Test / mục Enhancements trong Search Console.' }
)
$Checklist = @(
    'Bảng quy hoạch Schema Map cho toàn bộ cấu trúc website.',
    'Mã nguồn JSON-LD hoàn chỉnh, sạch cú pháp cho từng loại trang yêu cầu.',
    'Checklist đối chiếu các trường dữ liệu động (giá, tồn kho, ngày cập nhật, tác giả) với giao diện hiển thị.',
    'Hướng dẫn kiểm thử bằng Rich Results Test và theo dõi trên Google Search Console.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Triển khai dữ liệu cấu trúc Schema JSON-LD đạt Rich Results'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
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
