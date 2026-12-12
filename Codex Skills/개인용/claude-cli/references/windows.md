# 윈도우(PowerShell)에서 실행할 때

SKILL.md와 하위 문서의 명령은 맥 기준이다. 세션의 셸이 Windows PowerShell이면 아래처럼 바꿔 실행한다. 바꾼 것이 있으면 결과 끝에 한 줄로 알린다.

Windows PowerShell에서 Codex가 Claude CLI를 호출할 때 적용한다. 아래 명령은 Windows에서 실제 호출 검증 전이다.

## 1. 바꿔 쓰는 명령

- 현재 대화 전용 임시 폴더로 `Set-Location -LiteralPath $scratch`를 사용한다. PowerShell 5.1에는 `&&`가 없으므로 이동 성공을 확인한 뒤 호출한다.
- 로그 보기: `Get-Content -LiteralPath $errorPath -Tail 20`. 세션 ID는 `(Get-Content -LiteralPath $resultPath -Raw | ConvertFrom-Json).session_id`에서 읽는다.

- 맥 `touch "$run_dir/project.start"`
  → 윈도우 `New-Item -ItemType File -Force $runDir\project.start | Out-Null`
- 맥 `find "<폴더>" -type f -newer "$run_dir/project.start" -not -path "*/.git/*"`
  → 윈도우 `$t=(Get-Item $runDir\project.start).LastWriteTime; Get-ChildItem -LiteralPath "<폴더>" -Recurse -File | Where-Object { $_.LastWriteTime -gt $t -and $_.FullName -notmatch '\\.git\\' } | Select-Object FullName`
- 맥 `git status --short 2>/dev/null`
  → 윈도우 `git status --short 2>$null`
- 맥 `mkdir -p codex-test`
  → 윈도우 `New-Item -ItemType Directory -Force codex-test | Out-Null`
- 맥 경로 `codex-test/a.txt`
  → 윈도우 `codex-test\a.txt`. 공백이 든 경로는 따옴표로 감싸고, 확인 명령에는 `-LiteralPath`를 쓴다

## 2. 격리 실행 (쓰기 범위 B·C)

Windows에서도 같은 모델·강도·도구 제한을 적용한다. 아래는 PowerShell 7 기준이다. PowerShell 5.1에서 한글 또는 JSON 인자 인코딩 문제가 나면 PowerShell 7을 사용하거나 로컬 CLI와 인수 전달을 먼저 확인한다.

```powershell
$claudeArgs = @('--model','claude-fable-5-2','--effort',$effort,'--safe-mode','--restricted','--strict-mcp-config','--mcp-config',$mcpConfigPath,'--tools=','--output-format','json','-p')
if ($sessionId) { $claudeArgs += @('--resume',$sessionId) }
Get-Content -LiteralPath $promptPath -Raw -Encoding utf8 |
    & claude @claudeArgs 2> $errorPath | Set-Content -LiteralPath $resultPath -Encoding utf8
```

`$mcpConfigPath`는 `{"mcpServers":{}}`인 현재 실행 전용 파일이다. `$promptPath`, `$errorPath`, `$resultPath`도 이번 실행 전용 경로이며, 종료 코드와 JSON 응답을 확인한다.

## 3. 그 밖의 차이

- Windows에서 CLI 설치 직후 호출이 안 되면 새 PowerShell 창에서 `claude --version`과 `claude --help`를 확인한다.
- CLI 사용자 설정·인증 파일을 읽거나 고치지 않는다.
- 생성 이미지가 필요한 경우 `image.md`의 경로·결과 확인 규칙을 적용한다.
