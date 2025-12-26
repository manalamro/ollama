#!/bin/bash
# FAST_SETUP.sh - إعداد سريع لتحسين الأداء

echo "⚡ Setting up Ollama for maximum speed..."
echo ""

# Set OLLAMA_KEEP_ALIVE to keep model loaded in memory
export OLLAMA_KEEP_ALIVE=-1

echo "✅ OLLAMA_KEEP_ALIVE set to -1 (model stays in memory)"
echo ""
echo "📋 To make this permanent, add to your ~/.zshrc or ~/.bashrc:"
echo "   export OLLAMA_KEEP_ALIVE=-1"
echo ""
echo "🚀 Now run Ollama:"
echo "   ollama serve"
echo ""
echo "💡 Tip: Keep Ollama running to avoid model reload delays!"
