param(
  [Parameter(Mandatory = $true)][string]$InputFile,
  [Parameter(Mandatory = $true)][string]$OutputDocx
)

$ErrorActionPreference = 'Stop'
python "$PSScriptRoot\make-docx.py" --input $InputFile --output $OutputDocx
