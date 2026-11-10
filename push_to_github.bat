@echo off
echo ===================================================
echo   PUSH TELECOM CHURN PYTHON PROJECT TO GITHUB
echo ===================================================
echo.
echo Step 1: Go to https://github.com/new and create a repository.
echo Step 2: Copy the HTTPS repository URL.
echo.
set /p REPO_URL="Paste your GitHub Repository URL here and press Enter: "
echo.
echo Connecting to GitHub...
git remote remove origin 2>nul
git remote add origin %REPO_URL%
git branch -M main
echo.
echo Pushing files to GitHub...
git push -u origin main
echo.
echo ===================================================
echo   DONE! Check your GitHub page to see your project!
echo ===================================================
pause
