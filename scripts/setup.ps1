$ErrorActionPreference = 'Stop'
Set-Location "$PSScriptRoot\.."
if (!(Test-Path .venv\Scripts\python.exe)) {
 uv venv --python 3.11
 if ($LASTEXITCODE) {throw 'Python environment failed'}
}
uv pip install --link-mode copy -r requirements.txt
if ($LASTEXITCODE) {throw 'Install failed'}
if (!(Test-Path model.gguf)) {
 curl.exe -fL https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/resolve/main/SmolLM2-135M-Instruct-Q5_K_M.gguf -o model.gguf
 if ($LASTEXITCODE) {throw 'Download failed'}
}
if ((Get-FileHash model.gguf).Hash -ne '731D0C9CF598DADA9712242CEDDCCA88AA0502FC8F9B8F773917DF9F9113463A') {throw 'Check model download'}
