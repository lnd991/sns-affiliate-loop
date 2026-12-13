@echo off
REM ============================================================
REM SNS AI Generation - Complete Setup Script (Windows)
REM Run: scripts\setup-ai-generation.bat
REM ============================================================

cd /d "%~dp0\.."

echo 🚀 SNS AI Generation Setup
echo ==========================

echo.
echo 1️⃣  Checking Node.js...
node --version
npm --version

echo.
echo 2️⃣  Installing npm dependencies...
npm install node-fetch@2 2>nul || echo Already installed

echo.
echo 3️⃣  Setting up environment...
if not exist .env (
    copy .env.example .env
    echo ✅ Created .env from .env.example
    echo ⚠️  EDIT .env NOW with your API keys!
) else (
    echo ✅ .env already exists
)

echo.
echo 4️⃣  Generating AI generation queues...
node scripts\ai-generation-orchestrator.js --mode=queue

echo.
echo 5️⃣  Current status:
node scripts\ai-generation-orchestrator.js --mode=status

echo.
echo 6️⃣  Checking local models...
python --version 2>nul && (
    python -c "import flux" 2>nul && echo ✅ FLUX (Python) available || echo ⚠️  FLUX not installed. Install: pip install flux
    python -c "import TTS" 2>nul && echo ✅ Coqui TTS available || echo ⚠️  Coqui TTS not installed. Install: pip install TTS
) || echo ⚠️  Python not found

echo.
echo ==========================
echo 🎯 NEXT STEPS:
echo ==========================
echo.
echo 1. EDIT .env with your API keys:
echo    notepad .env
echo.
echo 2. Test single article (dry run):
echo    node scripts\ai-api-clients\run-all.js --slug=iteration-066-used-pc-windows11 --dry-run
echo.
echo 3. Run LOCAL models only (free):
echo    node scripts\ai-generation-orchestrator.js --mode=local
echo.
echo 4. Run API models (requires keys):
echo    node scripts\ai-api-clients\run-all.js
echo.
echo 5. Generate specific type only:
echo    node scripts\ai-api-clients\run-all.js --type=image
echo    node scripts\ai-api-clients\run-all.js --type=video
echo    node scripts\ai-api-clients\run-all.js --type=audio
echo.
echo 6. Monitor progress:
echo    Get-Content logs\ai-generation\*.log -Wait -Tail 10
echo.
echo 📁 Output locations:
echo    Videos:  drafts\sns\generated\video\<slug>\
echo    Images:  drafts\sns\generated\image\<slug>\
echo    Audio:   drafts\sns\generated\audio\<slug>\
echo    Music:   drafts\sns\generated\music\<slug>\
echo.
echo 📋 Queue management:
echo    Master:  drafts\sns\generation-queues\master-queue.json
echo    Summary: drafts\sns\generation-queues\QUEUE_SUMMARY.md
echo.
echo ✅ Setup complete!
pause