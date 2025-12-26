#!/bin/bash
# start_services.sh - سكريبت لتشغيل جميع الخدمات

echo "🚀 بدء تشغيل Hayallah AI Assistant Services..."
echo ""

# التحقق من تفعيل venv
if [ -z "$VIRTUAL_ENV" ]; then
    echo "⚠️  تفعيل البيئة الافتراضية..."
    source venv/bin/activate
fi

# التحقق من Ollama
echo "🔍 التحقق من Ollama..."
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama غير مثبت! يرجى تثبيته من https://ollama.ai"
    exit 1
fi

# التحقق من وجود النموذج
echo "🔍 التحقق من نموذج llama2..."
if ! ollama list | grep -q "llama2"; then
    echo "⚠️  نموذج llama2 غير موجود. يتم سحبه الآن..."
    ollama pull llama2
fi

# التحقق من قاعدة البيانات
if [ ! -f "hayallah.db" ]; then
    echo "📊 إنشاء قاعدة البيانات..."
    python create_database.py
fi

echo ""
echo "✅ كل شيء جاهز!"
echo ""
echo "📋 الخطوات التالية:"
echo ""
echo "1️⃣  افتح نافذة Terminal جديدة وشغّل:"
echo "   ollama serve"
echo ""
echo "2️⃣  افتح نافذة Terminal أخرى وشغّل:"
echo "   source venv/bin/activate"
echo "   python mcp_server.py"
echo ""
echo "3️⃣  افتح نافذة Terminal أخرى وشغّل:"
echo "   source venv/bin/activate"
echo "   python web_app.py"
echo ""
echo "4️⃣  افتح المتصفح واذهب إلى:"
echo "   http://localhost:8080"
echo ""
echo "💡 نصيحة: استخدم QUICK_START.md للحصول على دليل مفصل!"
