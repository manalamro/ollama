# دليل البدء السريع - Hayallah AI Assistant

## الخطوات المطلوبة لتشغيل النظام

### 1️⃣ التحقق من تثبيت Ollama

```bash
# تحقق من وجود Ollama
ollama --version

# إذا لم يكن مثبتاً، قم بتثبيته من: https://ollama.ai/download
```

### 2️⃣ تشغيل Ollama

افتح **نافذة Terminal منفصلة** واشغلها:

```bash
ollama serve
```

**اترك هذه النافذة مفتوحة!** يجب أن ترى رسالة مثل:
```
INFO[0000] server config env="map[OLLAMA_HOST:0.0.0.0:11434 OLLAMA_ORIGINS:*]"
INFO[0000] starting server...
```

### 3️⃣ سحب نموذج اللغة (إذا لم يكن موجوداً)

في **نافذة Terminal منفصلة أخرى**:

```bash
ollama pull llama2
```

هذا قد يستغرق بضع دقائق حسب سرعة الإنترنت.

### 4️⃣ تفعيل البيئة الافتراضية

```bash
cd /Users/manalamro/hayalla-project
source venv/bin/activate
```

### 5️⃣ التحقق من قاعدة البيانات

```bash
# إذا كانت قاعدة البيانات موجودة بالفعل، لا حاجة لتشغيل هذا
python create_database.py

# للتحقق من البيانات
python manage_data.py categories
```

### 6️⃣ تشغيل MCP Server

افتح **نافذة Terminal منفصلة** (بعد تفعيل venv):

```bash
cd /Users/manalamro/hayalla-project
source venv/bin/activate
python mcp_server.py
```

يجب أن ترى:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**اترك هذه النافذة مفتوحة!**

### 7️⃣ تشغيل Web Application

افتح **نافذة Terminal منفصلة أخرى** (بعد تفعيل venv):

```bash
cd /Users/manalamro/hayalla-project
source venv/bin/activate
python web_app.py
```

يجب أن ترى:
```
🚀 Starting Hayallah AI Assistant Web App...
🔗 Access at: http://localhost:8080
```

### 8️⃣ فتح التطبيق في المتصفح

افتح المتصفح واذهب إلى:
```
http://localhost:8080
```

## 🔍 التحقق من أن كل شيء يعمل

### التحقق من Health Check

```bash
curl http://localhost:8080/api/health
```

يجب أن ترى:
```json
{
  "status": "healthy",
  "service": "Hayallah AI Assistant",
  "ollama": "http://localhost:11434",
  "mcp_server": {
    "url": "http://localhost:8000",
    "status": "connected"
  }
}
```

### اختبار MCP Server

```bash
curl http://localhost:8000/categories
```

يجب أن ترى قائمة بالفئات.

### اختبار Ollama

```bash
curl http://localhost:11434/api/tags
```

يجب أن ترى قائمة بالنماذج المثبتة.

## 📝 أمثلة على الأسئلة للتجربة

### بالعربية:
- "ما هي منتجات Hayallah؟"
- "متى تأسست شركة Hayallah؟"
- "ما هي معايير الجودة في Hayallah؟"
- "أين توجد مزارع Hayallah؟"

### بالإنجليزية:
- "What products does Hayallah offer?"
- "When was Hayallah company established?"
- "What are Hayallah's quality standards?"
- "Tell me about Hayallah's distribution network"

## 🛠️ استكشاف الأخطاء

### المشكلة: MCP Server لا يعمل

**الحل:**
```bash
# تحقق من أن المنفذ 8000 غير مستخدم
lsof -ti:8000

# إذا كان مستخدماً، قم بإيقافه
kill $(lsof -ti:8000)

# ثم شغّل MCP Server مرة أخرى
python mcp_server.py
```

### المشكلة: Web App يقول أن MCP Server غير متصل

**الحل:**
1. تأكد من أن MCP Server يعمل على المنفذ 8000
2. تحقق من: `curl http://localhost:8000/`
3. يجب أن ترى: `{"service": "Hayallah MCP Server", "status": "active"}`

### المشكلة: Ollama لا يستجيب

**الحل:**
1. تأكد من أن `ollama serve` يعمل
2. تحقق من: `curl http://localhost:11434/api/tags`
3. تأكد من أن النموذج `llama2` مثبت: `ollama list`

### المشكلة: المنفذ 8080 مستخدم

**الحل:**
```bash
# إيقاف العملية التي تستخدم المنفذ
kill $(lsof -ti:8080)

# ثم شغّل Web App مرة أخرى
python web_app.py
```

### المشكلة: قاعدة البيانات فارغة

**الحل:**
```bash
# إعادة تعيين قاعدة البيانات بالبيانات الجديدة
python create_database.py --reset
# اكتب: yes
```

## 📊 إدارة البيانات

### عرض جميع المعلومات
```bash
python manage_data.py list
```

### البحث
```bash
python manage_data.py search "cheese"
```

### إضافة معلومات جديدة
```bash
python manage_data.py add
```

### عرض الفئات
```bash
python manage_data.py categories
```

## 🎯 ترتيب النوافذ المطلوبة

يجب أن تكون لديك **4 نافذة Terminal**:

1. **نافذة 1**: `ollama serve` (يجب أن تبقى مفتوحة)
2. **نافذة 2**: `python mcp_server.py` (يجب أن تبقى مفتوحة)
3. **نافذة 3**: `python web_app.py` (يجب أن تبقى مفتوحة)
4. **نافذة 4**: للاختبارات والأوامر الأخرى

## ✨ نصائح إضافية

1. **لا تغلق أي من النوافذ الثلاث الأولى** - يجب أن تبقى جميعها مفتوحة
2. **تحقق من Health Check** أولاً قبل استخدام التطبيق
3. **استخدم `manage_data.py`** لإضافة بيانات جديدة بسهولة
4. **الأسئلة بالعربية تعمل بشكل جيد** - النظام يدعم كلا اللغتين

## 🔗 الروابط المفيدة

- Web App: http://localhost:8080
- Health Check: http://localhost:8080/api/health
- MCP Server: http://localhost:8000
- MCP Categories: http://localhost:8000/categories
- Ollama API: http://localhost:11434
