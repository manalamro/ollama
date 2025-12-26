# 🔄 تعليمات إعادة التشغيل - Restart Instructions

## ⚠️ مهم: يجب إعادة تشغيل Web App!

بعد التحديثات الأخيرة، **يجب إعادة تشغيل Web App** لتفعيل الوضع السريع.

---

## خطوات إعادة التشغيل

### 1. إيقاف Web App الحالي

في Terminal الذي يشغّل Web App، اضغط:
```
Ctrl + C
```

### 2. إعادة تشغيل Web App

```bash
cd /Users/manalamro/hayalla-project
source venv/bin/activate
python web_app.py
```

---

## ✅ التحقق من أن الوضع السريع مفعّل

بعد إعادة التشغيل، جرب سؤال بسيط في الواجهة:

**مثال:** "What products does Hayallah offer?"

**النتيجة المتوقعة:**
- ⚡ إجابة في أقل من ثانية واحدة
- ✅ لا timeout
- ✅ نتائج مباشرة من قاعدة البيانات

---

## 🔧 إذا استمرت المشكلة

### تحقق من MCP Server:

```bash
# تحقق من أن MCP Server يعمل
curl http://localhost:8000/categories
```

يجب أن ترى:
```json
{"categories":["Products","History",...]}
```

### تحقق من Web App:

```bash
# تحقق من health
curl http://localhost:8080/api/health
```

يجب أن ترى:
```json
{"status":"healthy",...}
```

---

## 📊 الفرق بعد إعادة التشغيل

| قبل | بعد |
|-----|-----|
| 130+ ثانية ⏱️ | < 1 ثانية ⚡ |
| Timeout ❌ | إجابات فورية ✅ |
| يعتمد على Ollama | يعتمد على قاعدة البيانات فقط |

---

## 💡 تذكير

**الوضع السريع (Fast Mode) هو الافتراضي الآن!**

- ✅ سريع جداً (< 1 ثانية)
- ✅ موثوق (لا يعتمد على Ollama)
- ✅ يعمل دائماً

**إعادة التشغيل مطلوبة لتطبيق التغييرات! 🔄**
