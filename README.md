# Hayallah AI Assistant

تطبيق ذكي يجمع بين Ollama و MCP Server و LangGraph لإنشاء مساعد ذكي يستخدم قاعدة بيانات للمعلومات.

## المكونات الرئيسية

1. **Ollama** - نموذج اللغة المحلي
2. **MCP Server** - خادم API للوصول إلى قاعدة البيانات
3. **LangGraph** - ربط المكونات ببعضها
4. **Web App** - واجهة ويب للتفاعل مع المساعد
5. **Database** - قاعدة بيانات SQLite تحتوي على معلومات شركة Hayallah

## التثبيت والإعداد

### 1. تثبيت المتطلبات

```bash
# تفعيل البيئة الافتراضية
source venv/bin/activate

# تثبيت المكتبات
pip install -r requirements.txt
```

### 2. إعداد قاعدة البيانات

```bash
python create_database.py
```

هذا سينشئ قاعدة البيانات `hayallah.db` مع بيانات نموذجية.

### 3. تثبيت وتشغيل Ollama

```bash
# تثبيت Ollama (إذا لم يكن مثبتاً)
# زيارة: https://ollama.ai/download

# تشغيل Ollama
ollama serve

# في نافذة أخرى، سحب نموذج llama2
ollama pull llama2
```

### 4. تشغيل MCP Server

```bash
python mcp_server.py
```

سيبدأ الخادم على `http://localhost:8000`

### 5. تشغيل Web App

```bash
python web_app.py
```

سيبدأ التطبيق على `http://localhost:8080`

## استخدام النظام

### الواجهة الرئيسية

افتح المتصفح واذهب إلى: `http://localhost:8080`

يمكنك:
- طرح أسئلة حول شركة Hayallah
- إضافة معلومات جديدة إلى قاعدة البيانات
- عرض الفئات المتاحة

### API Endpoints

#### طرح سؤال
```bash
POST http://localhost:8080/api/ask
Content-Type: application/json

{
  "question": "ما هي منتجات Hayallah؟"
}
```

#### إضافة معلومات جديدة
```bash
POST http://localhost:8080/api/add-info
Content-Type: application/json

{
  "category": "Products",
  "subcategory": "Dairy",
  "title": "Hayallah Yogurt",
  "content": "طبيعي وطازج",
  "source": "User"
}
```

#### الحصول على الفئات
```bash
GET http://localhost:8080/api/categories
```

#### التحقق من حالة النظام
```bash
GET http://localhost:8080/api/health
```

## إدارة البيانات

### استخدام أداة إدارة البيانات

```bash
# عرض جميع المعلومات
python manage_data.py list

# البحث في قاعدة البيانات
python manage_data.py search "cheese"

# عرض جميع الفئات
python manage_data.py categories

# إضافة معلومات جديدة (وضع تفاعلي)
python manage_data.py add

# إضافة سريعة
python manage_data.py add-quick "Products" "Product Title" "Content here" "Source"

# حذف سجل
python manage_data.py delete <id>
```

## استخدام LangGraph Agent

يمكنك استخدام `hayallah_agent.py` الذي يستخدم LangGraph للعمل مع قاعدة البيانات:

```python
from hayallah_agent import ask_question

answer = ask_question("What products does Hayallah offer?")
print(answer)
```

أو للتشغيل المباشر:

```bash
python hayallah_agent.py
```

## البنية المعمارية

```
User Question
    ↓
Web App (web_app.py)
    ↓
Agent (hayallah_agent_simple.py أو hayallah_agent.py)
    ↓
┌─────────────┬──────────────┐
│             │              │
MCP Server    Ollama        LangGraph
(localhost:8000)  (localhost:11434)  (Workflow)
│             │
└──────┬──────┘
       │
   Database
  (hayallah.db)
```

## الملفات الرئيسية

- `web_app.py` - تطبيق FastAPI الرئيسي
- `mcp_server.py` - خادم MCP للوصول إلى قاعدة البيانات
- `hayallah_agent.py` - Agent باستخدام LangGraph
- `hayallah_agent_simple.py` - Agent بسيط بدون LangGraph
- `create_database.py` - إنشاء وإعداد قاعدة البيانات
- `manage_data.py` - أداة لإدارة البيانات من سطر الأوامر
- `hayallah.db` - قاعدة البيانات SQLite
- `requirements.txt` - قائمة المكتبات المطلوبة

## الفئات المتاحة في قاعدة البيانات

- **Products** - المنتجات (Dairy, Cheese, Yogurt, etc.)
- **History** - تاريخ الشركة
- **Values** - القيم والمبادئ
- **Service** - الخدمات
- **Production** - الإنتاج
- **Nutrition** - المعلومات الغذائية

## ملاحظات

- تأكد من تشغيل Ollama و MCP Server قبل استخدام التطبيق
- يمكنك إضافة معلومات جديدة من خلال الواجهة أو أداة إدارة البيانات
- النظام يدعم اللغة العربية والإنجليزية
