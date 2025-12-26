# 💡 نصائح للتجربة - Hayallah AI Assistant

## ✅ الحالة الحالية

- ✅ Ollama مثبت والنموذج `llama2` موجود
- ⚠️  المنفذ 8000 مستخدم (MCP Server قد يكون يعمل)
- ⚠️  المنفذ 8080 مستخدم (Web App قد يكون يعمل)

## 🚀 الخطوات السريعة

### الطريقة 1: التحقق من الخدمات الحالية

افتح المتصفح وجرب:
```
http://localhost:8080/api/health
```

إذا رأيت:
```json
{
  "status": "healthy",
  "mcp_server": {
    "status": "connected"
  }
}
```

**إذاً كل شيء يعمل!** اذهب مباشرة إلى:
```
http://localhost:8080
```

### الطريقة 2: إعادة تشغيل كل شيء (إذا لم يعمل)

#### 1. إيقاف الخدمات الحالية

```bash
# إيقاف MCP Server
kill $(lsof -ti:8000)

# إيقاف Web App
kill $(lsof -ti:8080)

# التحقق من Ollama (اتركه يعمل إذا كان يعمل)
# ollama serve
```

#### 2. تشغيل الخدمات بالترتيب

**نافذة Terminal 1** (Ollama):
```bash
ollama serve
```
اترك هذه النافذة مفتوحة

**نافذة Terminal 2** (MCP Server):
```bash
cd /Users/manalamro/hayalla-project
source venv/bin/activate
python mcp_server.py
```
يجب أن ترى: `INFO:     Uvicorn running on http://0.0.0.0:8000`

**نافذة Terminal 3** (Web App):
```bash
cd /Users/manalamro/hayalla-project
source venv/bin/activate
python web_app.py
```
يجب أن ترى: `🚀 Starting Hayallah AI Assistant Web App...`

#### 3. فتح التطبيق

افتح المتصفح:
```
http://localhost:8080
```

## 🎯 نصائح للتجربة

### 1. ابدأ بأسئلة بسيطة

**بالعربية:**
- "ما هي منتجات Hayallah؟"
- "متى تأسست الشركة؟"
- "أخبرني عن الجبن الأبيض"

**بالإنجليزية:**
- "What products does Hayallah offer?"
- "When was the company established?"
- "Tell me about white cheese"

### 2. جرب أسئلة متقدمة

- "ما هي أنواع الحليب المتوفرة؟"
- "أين توجد منشآت الإنتاج؟"
- "ما هي معايير الجودة؟"
- "كيف يمكنني التواصل مع خدمة العملاء؟"

### 3. أضف معلومات جديدة

**من خلال الواجهة:**
افتح: `http://localhost:8080`

**من سطر الأوامر:**
```bash
python manage_data.py add
```

### 4. استكشف قاعدة البيانات

```bash
# عرض الفئات
python manage_data.py categories

# البحث
python manage_data.py search "milk"

# عرض جميع البيانات
python manage_data.py list
```

## 🔍 التحقق من أن كل شيء يعمل

### اختبار سريع:

```bash
# 1. التحقق من MCP Server
curl http://localhost:8000/categories

# 2. التحقق من Web App
curl http://localhost:8080/api/health

# 3. التحقق من Ollama
curl http://localhost:11434/api/tags
```

## ❗ مشاكل شائعة وحلولها

### المشكلة: "MCP server is not available"

**الحل:**
```bash
# تأكد من أن MCP Server يعمل
python mcp_server.py
```

### المشكلة: "Error connecting to database"

**الحل:**
```bash
# تحقق من وجود قاعدة البيانات
ls -la hayallah.db

# إذا لم تكن موجودة، أنشئها
python create_database.py
```

### المشكلة: "Connection refused" من Ollama

**الحل:**
```bash
# تأكد من أن Ollama يعمل
ollama serve

# في نافذة أخرى، تحقق من النماذج
ollama list
```

### المشكلة: الإجابة بطيئة

**هذا طبيعي!** النموذج المحلي يستغرق وقتاً للتفكير. انتظر قليلاً.

## 📊 أمثلة على الاستخدام

### إضافة منتج جديد:

```bash
python manage_data.py add
```

ثم أدخل:
- Category: `Products`
- Subcategory: `Dairy`
- Title: `Hayallah Chocolate Milk`
- Content: `Delicious chocolate milk made with premium cocoa...`
- Source: `Product Development`

### البحث عن منتج:

```bash
python manage_data.py search "cheese"
```

### عرض جميع المنتجات:

```bash
python manage_data.py list | grep -A 10 "Products"
```

## ✨ نصائح متقدمة

1. **استخدم Health Check** دائماً قبل البدء
2. **احتفظ بالنوافذ الثلاث مفتوحة** - Ollama, MCP Server, Web App
3. **استخدم `manage_data.py`** لإدارة البيانات بسهولة
4. **جرب أسئلة بالعربية والإنجليزية** - النظام يدعم كليهما
5. **أضف بيانات جديدة** لجعل الإجابات أكثر دقة

## 🎓 ما الذي يجب أن تراه

عندما تعمل كل شيء بشكل صحيح:

1. **Ollama** - رسالة في Terminal: `starting server...`
2. **MCP Server** - رسالة: `Uvicorn running on http://0.0.0.0:8000`
3. **Web App** - رسالة: `🚀 Starting Hayallah AI Assistant Web App...`
4. **المتصفح** - صفحة ويب جميلة مع حقل لإدخال الأسئلة

## 🔗 روابط مفيدة

- الواجهة الرئيسية: http://localhost:8080
- Health Check: http://localhost:8080/api/health
- MCP Server: http://localhost:8000
- الفئات: http://localhost:8000/categories

---

**جاهز للبدء! 🚀**
