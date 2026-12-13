@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "GITBASH="
for %%G in ("%ProgramFiles%\Git\bin\bash.exe" "%LOCALAPPDATA%\Programs\Git\bin\bash.exe" "%ProgramFiles(x86)%\Git\bin\bash.exe") do if exist "%%~fG" set "GITBASH=%%~fG"
if not defined GITBASH for /f "delims=" %%G in ('where git.exe 2^>nul') do if exist "%%~dpG..\bin\bash.exe" set "GITBASH=%%~dpG..\bin\bash.exe"
if not defined GITBASH (
  echo Git for Windows is required. https://git-scm.com/download/win
  pause
  exit /b 1
)
chcp 65001 >nul
set "LANG=ru_RU.UTF-8"
set "CHERE_INVOKING=1"
"%GITBASH%" --login -c "bash tools/publish.sh"
set "STATUS=%ERRORLEVEL%"
if not "%STATUS%"=="0" echo Publication did not complete.
pause
exit /b %STATUS%
