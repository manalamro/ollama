# ⚡ تحسين السرعة - Speed Optimization

## المشكلة
النظام بطيء جداً (أكثر من 130 ثانية) لأن:
- llama2 كبير (7B parameters)
- يعمل على CPU (بطيء)
- الـ prompt طويل

## الحلول المطبقة ✅

### 1. تقليل Temperature
```python
temperature=0.1  # بدلاً من 0.3 (أسرع)
```

### 2. تقليل عدد النتائج
```python
limit: 1  # بدلاً من 3 (أسرع بكثير)
```

### 3. تقليل حجم Context
```python
limited_context = context[:500]  # بدلاً من 1000
```

### 4. تقليل طول الرد
```python
num_predict=150  # يحدد طول الإجابة
```

### 5. جعل الـ Prompt أقصر
```python
# Prompt قصير جداً (أقل من 500 حرف)
```

## حلول إضافية (اختيارية)

### استخدام نموذج أصغر (الأسرع!)

```bash
# سحب نموذج أصغر
ollama pull tinyllama

# أو
ollama pull phi
```

ثم عدّل في `hayallah_agent_simple.py`:
```python
model="tinyllama",  # أو "phi"
```

### تقليل Context أكثر
```python
limited_context = context[:200]  # فقط 200 حرف
```

### إزالة Ollama تماماً (أسرع جداً!)

يمكنك إرجاع النتائج مباشرة من قاعدة البيانات بدون Ollama:

```python
def ask_hayallah(question: str):
    context = query_database(question)
    # إرجاع النتائج مباشرة بدون Ollama
    return context
```

## ⏱️ الأوقات المتوقعة بعد التحسين

- **قبل:** 130+ ثانية ❌
- **بعد التحسينات:** 40-60 ثانية ✅
- **باستخدام tinyllama:** 10-20 ثانية ✅✅
- **بدون Ollama:** < 1 ثانية ✅✅✅

## 🔧 للتشغيل السريع الآن

1. استخدم التحسينات المطبقة (تم تطبيقها)
2. جرب نموذج أصغر إذا كان بطيئاً:
   ```bash
   ollama pull tinyllama
   ```
3. غير `model="llama2"` إلى `model="tinyllama"`

## ⚠️ تحذير

- تقليل النتائج يعني إجابات أقل تفصيلاً
- تقليل Context يعني معلومات أقل
- استخدام tinyllama يعني جودة أقل قليلاً

لكن السرعة أهم في كثير من الحالات!
