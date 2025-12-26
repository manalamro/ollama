#!/usr/bin/env python3
# manage_data.py - أداة لإدارة بيانات قاعدة البيانات Hayallah
"""
أداة لإدارة بيانات قاعدة البيانات Hayallah
يمكن استخدامها لإضافة وعرض وتعديل المعلومات
"""
import sqlite3
import sys
from typing import Optional, List, Dict
from datetime import datetime

def get_db_connection():
    """إنشاء اتصال بقاعدة البيانات"""
    conn = sqlite3.connect('hayallah.db')
    conn.row_factory = sqlite3.Row
    return conn

def add_info(category: str, title: str, content: str, 
             subcategory: Optional[str] = None, 
             source: str = "Command Line Tool",
             tags: Optional[str] = None):
    """إضافة معلومات جديدة إلى قاعدة البيانات"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('''
            INSERT INTO hayallah_info (category, subcategory, title, content, source, tags)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (category, subcategory, title, content, source, tags))
        
        conn.commit()
        info_id = cursor.lastrowid
        print(f"✅ تمت إضافة المعلومات بنجاح! (ID: {info_id})")
        return info_id
    except Exception as e:
        print(f"❌ خطأ في إضافة المعلومات: {e}")
        return None
    finally:
        conn.close()

def list_all_info(limit: int = 50):
    """عرض جميع المعلومات من قاعدة البيانات"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, category, subcategory, title, content, source, tags, created_at
        FROM hayallah_info
        ORDER BY created_at DESC
        LIMIT ?
    ''', (limit,))
    
    results = cursor.fetchall()
    conn.close()
    
    if not results:
        print("📭 لا توجد معلومات في قاعدة البيانات")
        return []
    
    print(f"\n📊 تم العثور على {len(results)} سجل:\n")
    print("=" * 100)
    
    for row in results:
        print(f"\n🆔 ID: {row['id']}")
        print(f"📁 Category: {row['category']}")
        if row['subcategory']:
            print(f"   └─ Subcategory: {row['subcategory']}")
        print(f"📌 Title: {row['title']}")
        print(f"📝 Content: {row['content'][:100]}..." if len(row['content']) > 100 else f"📝 Content: {row['content']}")
        print(f"📚 Source: {row['source']}")
        if row['tags']:
            print(f"🏷️  Tags: {row['tags']}")
        print(f"📅 Created: {row['created_at']}")
        print("-" * 100)
    
    return results

def search_info(query: str, category: Optional[str] = None, limit: int = 20):
    """البحث في قاعدة البيانات"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    search_term = f"%{query}%"
    
    if category:
        cursor.execute('''
            SELECT id, category, subcategory, title, content, source, tags
            FROM hayallah_info
            WHERE (content LIKE ? OR title LIKE ?)
            AND category = ?
            LIMIT ?
        ''', (search_term, search_term, category, limit))
    else:
        cursor.execute('''
            SELECT id, category, subcategory, title, content, source, tags
            FROM hayallah_info
            WHERE content LIKE ? OR title LIKE ?
            LIMIT ?
        ''', (search_term, search_term, limit))
    
    results = cursor.fetchall()
    conn.close()
    
    if not results:
        print(f"🔍 لم يتم العثور على نتائج للبحث: '{query}'")
        return []
    
    print(f"\n🔍 تم العثور على {len(results)} نتيجة للبحث: '{query}'\n")
    print("=" * 100)
    
    for row in results:
        print(f"\n🆔 ID: {row['id']}")
        print(f"📁 Category: {row['category']}")
        if row['subcategory']:
            print(f"   └─ Subcategory: {row['subcategory']}")
        print(f"📌 Title: {row['title']}")
        print(f"📝 Content: {row['content'][:150]}..." if len(row['content']) > 150 else f"📝 Content: {row['content']}")
        print("-" * 100)
    
    return results

def get_categories():
    """الحصول على جميع الفئات"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT category, COUNT(*) as count FROM hayallah_info GROUP BY category ORDER BY category")
    categories = cursor.fetchall()
    conn.close()
    
    if not categories:
        print("📭 لا توجد فئات في قاعدة البيانات")
        return []
    
    print("\n📁 الفئات المتاحة:\n")
    for row in categories:
        print(f"  • {row['category']} ({row['count']} سجل)")
    
    return [row['category'] for row in categories]

def delete_info(info_id: int):
    """حذف معلومات من قاعدة البيانات"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # التحقق من وجود السجل
    cursor.execute("SELECT id, title FROM hayallah_info WHERE id = ?", (info_id,))
    record = cursor.fetchone()
    
    if not record:
        print(f"❌ لا يوجد سجل بالـ ID: {info_id}")
        conn.close()
        return False
    
    # حذف السجل
    cursor.execute("DELETE FROM hayallah_info WHERE id = ?", (info_id,))
    conn.commit()
    conn.close()
    
    print(f"✅ تم حذف السجل: {record['title']} (ID: {info_id})")
    return True

def interactive_add():
    """وضع تفاعلي لإضافة معلومات"""
    print("\n➕ إضافة معلومات جديدة")
    print("=" * 50)
    
    category = input("📁 الفئة (Category) [مطلوب]: ").strip()
    if not category:
        print("❌ الفئة مطلوبة!")
        return
    
    subcategory = input("📂 الفئة الفرعية (Subcategory) [اختياري]: ").strip() or None
    
    title = input("📌 العنوان (Title) [مطلوب]: ").strip()
    if not title:
        print("❌ العنوان مطلوب!")
        return
    
    print("📝 المحتوى (Content) [مطلوب]:")
    print("   (أدخل النص، اضغط Enter ثم اكتب 'END' في سطر جديد للانتهاء)")
    content_lines = []
    while True:
        line = input()
        if line.strip().upper() == 'END':
            break
        content_lines.append(line)
    content = '\n'.join(content_lines).strip()
    
    if not content:
        print("❌ المحتوى مطلوب!")
        return
    
    source = input("📚 المصدر (Source) [افتراضي: Command Line Tool]: ").strip() or "Command Line Tool"
    tags = input("🏷️  العلامات (Tags) [اختياري، مفصولة بفواصل]: ").strip() or None
    
    confirm = input(f"\n✅ تأكيد الإضافة؟ (y/n): ").strip().lower()
    if confirm == 'y':
        add_info(category, title, content, subcategory, source, tags)
    else:
        print("❌ تم إلغاء العملية")

def main():
    """الدالة الرئيسية"""
    if len(sys.argv) < 2:
        print("""
📚 أداة إدارة بيانات Hayallah Database

الاستخدام:
  python manage_data.py <command> [options]

الأوامر المتاحة:
  list                    - عرض جميع المعلومات
  search <query>          - البحث في قاعدة البيانات
  categories              - عرض جميع الفئات
  add                     - إضافة معلومات جديدة (وضع تفاعلي)
  delete <id>             - حذف سجل بالـ ID
  add-quick               - إضافة سريعة (سطر واحد)

أمثلة:
  python manage_data.py list
  python manage_data.py search "cheese"
  python manage_data.py categories
  python manage_data.py add
  python manage_data.py delete 5
        """)
        return
    
    command = sys.argv[1].lower()
    
    if command == "list":
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 50
        list_all_info(limit)
    
    elif command == "search":
        if len(sys.argv) < 3:
            print("❌ يرجى إدخال كلمة البحث")
            return
        query = " ".join(sys.argv[2:])
        category = None
        if "--category" in sys.argv:
            cat_idx = sys.argv.index("--category")
            if cat_idx + 1 < len(sys.argv):
                category = sys.argv[cat_idx + 1]
        search_info(query, category)
    
    elif command == "categories":
        get_categories()
    
    elif command == "add":
        interactive_add()
    
    elif command == "add-quick":
        if len(sys.argv) < 6:
            print("❌ الاستخدام: python manage_data.py add-quick <category> <title> <content> <source> [subcategory]")
            return
        category = sys.argv[2]
        title = sys.argv[3]
        content = sys.argv[4]
        source = sys.argv[5]
        subcategory = sys.argv[6] if len(sys.argv) > 6 else None
        add_info(category, title, content, subcategory, source)
    
    elif command == "delete":
        if len(sys.argv) < 3:
            print("❌ يرجى إدخال ID السجل المراد حذفه")
            return
        try:
            info_id = int(sys.argv[2])
            delete_info(info_id)
        except ValueError:
            print("❌ ID يجب أن يكون رقماً")
    
    else:
        print(f"❌ أمر غير معروف: {command}")
        print("استخدم 'python manage_data.py' لعرض المساعدة")

if __name__ == "__main__":
    main()
