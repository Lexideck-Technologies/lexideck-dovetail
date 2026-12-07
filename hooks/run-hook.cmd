: << 'CMDBLOCK'
@echo off
REM Polyglot wrapper: cmd.exe runs the batch block below, and bash reads the
REM whole thing as a quoted heredoc it never executes, then falls through to the
REM Unix section at the bottom. One file, both platforms, no extension games.
REM
REM Why this exists rather than calling the hook script directly: invoking it
REM needs a bash, and "shell": "bash" in hooks.json only helps where the harness
REM honours it and bash is already on PATH. Here the batch block goes looking.
REM
REM Why the hook scripts have no .sh extension: Claude Code's Windows handling
REM prepends bash to any command containing .sh, which would wrap this wrapper.
REM
REM The code in this file is obra/superpowers hooks/run-hook.cmd, commit
REM 31bbbe2dbb6ea718c410f1d858c7fdffb12ea678, with its comments rewritten.
REM It is used under the MIT License, whose notice follows. The rest of
REM this repository's licensing does not apply to this file.
REM
REM Usage: run-hook.cmd <script-name> [args...]
REM
REM MIT License
REM
REM Copyright (c) 2025 Jesse Vincent
REM
REM Permission is hereby granted, free of charge, to any person obtaining a copy
REM of this software and associated documentation files (the "Software"), to deal
REM in the Software without restriction, including without limitation the rights
REM to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
REM copies of the Software, and to permit persons to whom the Software is
REM furnished to do so, subject to the following conditions:
REM
REM The above copyright notice and this permission notice shall be included in all
REM copies or substantial portions of the Software.
REM
REM THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
REM IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
REM FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
REM AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
REM LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
REM OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
REM SOFTWARE.

if "%~1"=="" (
    echo run-hook.cmd: missing script name >&2
    exit /b 1
)

set "HOOK_DIR=%~dp0"

REM Git for Windows, standard locations first
if exist "C:\Program Files\Git\bin\bash.exe" (
    "C:\Program Files\Git\bin\bash.exe" "%HOOK_DIR%%~1" %2 %3 %4 %5 %6 %7 %8 %9
    exit /b %ERRORLEVEL%
)
if exist "C:\Program Files (x86)\Git\bin\bash.exe" (
    "C:\Program Files (x86)\Git\bin\bash.exe" "%HOOK_DIR%%~1" %2 %3 %4 %5 %6 %7 %8 %9
    exit /b %ERRORLEVEL%
)

REM Anything else that put a bash on PATH -- MSYS2, Cygwin, a custom install
where bash >nul 2>nul
if %ERRORLEVEL% equ 0 (
    bash "%HOOK_DIR%%~1" %2 %3 %4 %5 %6 %7 %8 %9
    exit /b %ERRORLEVEL%
)

REM No bash anywhere. Exit 0 on purpose: a machine that cannot run the hook
REM should still get the skills, just without the hooks.
REM Failing here would turn a missing convenience into a broken install.
exit /b 0
CMDBLOCK

# Unix falls through to here, the heredoc above having consumed the batch block.
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SCRIPT_NAME="$1"
shift
exec bash "${SCRIPT_DIR}/${SCRIPT_NAME}" "$@"
