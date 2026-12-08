@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" python -m venv .venv
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --noconfirm --clean --windowed --name QuizPygame main.py
if errorlevel 1 exit /b 1
copy /y "pylogo.bmp" "dist\QuizPygame\pylogo.bmp" >nul
xcopy /e /i /y "Sprites" "dist\QuizPygame\Sprites" >nul
xcopy /e /i /y "audios" "dist\QuizPygame\audios" >nul
echo Build concluido em dist\QuizPygame
