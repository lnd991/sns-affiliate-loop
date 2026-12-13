#!/bin/bash
# ============================================================
# SNS AI Generation - Complete Setup Script
# Run: bash scripts/setup-ai-generation.sh
# ============================================================

set -e

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "🚀 SNS AI Generation Setup"
echo "=========================="

# 1. Check Node.js
echo ""
echo "1️⃣  Checking Node.js..."
node --version
npm --version

# 2. Install dependencies
echo ""
echo "2️⃣  Installing npm dependencies..."
npm install node-fetch@2 2>/dev/null || true

# 3. Create .env from example
echo ""
echo "3️⃣  Setting up environment..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Created .env from .env.example"
    echo "⚠️  EDIT .env NOW with your API keys!"
else
    echo "✅ .env already exists"
fi

# 4. Generate queues
echo ""
echo "4️⃣  Generating AI generation queues..."
node scripts/ai-generation-orchestrator.js --mode=queue

# 5. Show status
echo ""
echo "5️⃣  Current status:"
node scripts/ai-generation-orchestrator.js --mode=status

# 6. Check local models
echo ""
echo "6️⃣  Checking local models..."

# FLUX
if command -v python3 &> /dev/null; then
    if python3 -c "import flux" 2>/dev/null; then
        echo "✅ FLUX (Python) available"
    else
        echo "⚠️  FLUX not installed. Install: pip install flux"
    fi
else
    echo "⚠️  Python3 not found"
fi

# Coqui TTS
if python3 -c "import TTS" 2>/dev/null; then
    echo "✅ Coqui TTS available"
else
    echo "⚠️  Coqui TTS not installed. Install: pip install TTS"
fi

# 7. Show next steps
echo ""
echo "=========================="
echo "🎯 NEXT STEPS:"
echo "=========================="
echo ""
echo "1. EDIT .env with your API keys:"
echo "   nano .env"
echo ""
echo "2. Test single article (dry run):"
echo "   node scripts/ai-api-clients/run-all.js --slug=iteration-066-used-pc-windows11 --dry-run"
echo ""
echo "3. Run LOCAL models only (free):"
echo "   node scripts/ai-generation-orchestrator.js --mode=local"
echo ""
echo "4. Run API models (requires keys):"
echo "   node scripts/ai-api-clients/run-all.js"
echo ""
echo "5. Generate specific type only:"
echo "   node scripts/ai-api-clients/run-all.js --type=image"
echo "   node scripts/ai-api-clients/run-all.js --type=video"
echo "   node scripts/ai-api-clients/run-all.js --type=audio"
echo ""
echo "6. Monitor progress:"
echo "   tail -f logs/ai-generation/*.log"
echo ""
echo "📁 Output locations:"
echo "   Videos:  drafts/sns/generated/video/<slug>/"
echo "   Images:  drafts/sns/generated/image/<slug>/"
echo "   Audio:   drafts/sns/generated/audio/<slug>/"
echo "   Music:   drafts/sns/generated/music/<slug>/"
echo ""
echo "📋 Queue management:"
echo "   Master:  drafts/sns/generation-queues/master-queue.json"
echo "   Summary: drafts/sns/generation-queues/QUEUE_SUMMARY.md"
echo ""
echo "✅ Setup complete!"