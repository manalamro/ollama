# create_database.py
import sqlite3

def setup_database():
    # Connect to SQLite (creates file if doesn't exist)
    conn = sqlite3.connect('hayallah.db')
    cursor = conn.cursor()
    
    # Create main info table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS hayallah_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT NOT NULL,
        subcategory TEXT,
        title TEXT NOT NULL,
        content TEXT NOT NULL,
        source TEXT,
        tags TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    # Check if data already exists
    cursor.execute("SELECT COUNT(*) FROM hayallah_info")
    count = cursor.fetchone()[0]
    
    # Insert sample data only if table is empty
    if count == 0:
        sample_data = [
            # Products - Dairy
            ('Products', 'Dairy', 'Hayallah Fresh Milk',
             'High-quality fresh milk from our farm-raised cows. Available in 1L, 2L, and 500ml packages. Rich in calcium and protein, pasteurized for safety.', 'Product Catalog'),
            
            ('Products', 'Dairy', 'Hayallah Full Cream Milk',
             'Full cream milk with 3.5% fat content. Perfect for coffee, cooking, and direct consumption. Available in 1L and 2L packages.', 'Product Catalog'),
            
            ('Products', 'Dairy', 'Hayallah Low Fat Milk',
             'Low fat milk with 1.5% fat content. Ideal for health-conscious consumers. Rich in protein and calcium with reduced fat content.', 'Product Catalog'),
            
            # Products - Cheese
            ('Products', 'Cheese', 'Hayallah White Cheese',
             'Soft white cheese made from fresh milk, perfect for salads and sandwiches. Mild flavor, creamy texture. Available in 200g, 400g, and 1kg packages.', 'Product Catalog'),
            
            ('Products', 'Cheese', 'Hayallah Cheddar Cheese',
             'Aged cheddar cheese with sharp, tangy flavor. Perfect for sandwiches, burgers, and cooking. Available in slices (250g) and blocks (500g).', 'Product Catalog'),
            
            ('Products', 'Cheese', 'Hayallah Mozzarella Cheese',
             'Fresh mozzarella cheese ideal for pizzas and pasta dishes. Melts beautifully, mild flavor. Available in 250g and 500g packages.', 'Product Catalog'),
            
            # Products - Yogurt
            ('Products', 'Yogurt', 'Hayallah Natural Yogurt',
             'Thick, creamy natural yogurt made from fresh milk. No added sugar, perfect for breakfast bowls and smoothies. Available in 500g and 1kg containers.', 'Product Catalog'),
            
            ('Products', 'Yogurt', 'Hayallah Flavored Yogurt',
             'Delicious flavored yogurt in strawberry, vanilla, and peach flavors. Made with real fruit, available in 200g cups and 1kg family packs.', 'Product Catalog'),
            
            # History
            ('History', 'Foundation', 'Company Establishment',
             'Hayallah Company was established in 1995 in Riyadh, Saudi Arabia. Started as a small dairy farm and has grown into one of the leading dairy producers in the Kingdom.', 'Official Website'),
            
            ('History', 'Growth', 'Company Expansion',
             'In 2005, Hayallah expanded operations with new production facilities in Dammam and Jeddah. By 2015, we had established a nationwide distribution network.', 'Company Archives'),
            
            ('History', 'Achievements', 'Awards and Recognition',
             'Hayallah has won multiple awards for quality and innovation including "Best Dairy Product" in 2018 and "Innovation in Food Industry" in 2020.', 'Company Records'),
            
            # Values
            ('Values', 'Quality', 'Quality Standards',
             'We commit to highest quality standards from farm to consumer. All products undergo rigorous testing and quality control at every stage of production.', 'Value Statement'),
            
            ('Values', 'Sustainability', 'Environmental Responsibility',
             'Hayallah is committed to sustainable practices including water conservation, renewable energy use, and eco-friendly packaging initiatives.', 'Sustainability Report'),
            
            ('Values', 'Innovation', 'Innovation and Technology',
             'We continuously invest in the latest dairy processing technology and innovative product development to meet evolving consumer needs.', 'Company Policy'),
            
            ('Values', 'Community', 'Community Support',
             'Hayallah actively supports local communities through employment opportunities, local supplier partnerships, and community development programs.', 'CSR Report'),
            
            # Service
            ('Service', 'Distribution', 'Distribution Network',
             'We deliver our products across the Kingdom through modern distribution network covering all major cities and regions. Products available in supermarkets, hypermarkets, and local stores.', 'Distribution Dept'),
            
            ('Service', 'Customer Service', 'Customer Support',
             'Our customer service team is available 24/7 via phone (800-123-4567), email (support@hayallah.sa), and social media channels to assist customers.', 'Customer Service Guide'),
            
            ('Service', 'Online Ordering', 'E-Commerce Platform',
             'Customers can order Hayallah products online through our website and mobile app. We offer home delivery service to most areas in major cities.', 'E-Commerce Guide'),
            
            # Production
            ('Production', 'Farms', 'Dairy Farms',
             'Hayallah owns and operates multiple dairy farms across Saudi Arabia. Our farms follow strict animal welfare standards and modern farming practices.', 'Farm Operations'),
            
            ('Production', 'Processing', 'Processing Facilities',
             'State-of-the-art processing facilities in Riyadh, Dammam, and Jeddah. All facilities are ISO 22000 certified for food safety management.', 'Production Guide'),
            
            ('Production', 'Packaging', 'Packaging Standards',
             'We use high-quality, food-grade packaging materials. Our packaging is designed to preserve freshness and extend shelf life while maintaining product quality.', 'Quality Standards'),
            
            # Nutrition
            ('Nutrition', 'Health Benefits', 'Milk Nutrition',
             'Hayallah milk is rich in essential nutrients including calcium for bone health, protein for muscle development, Vitamin D, and B vitamins. Regular consumption supports overall health.', 'Nutrition Guide'),
            
            ('Nutrition', 'Dietary Information', 'Product Labels',
             'All Hayallah products include detailed nutrition labels with information about calories, macronutrients, vitamins, and minerals. Products suitable for various dietary needs.', 'Nutrition Dept')
        ]
        
        cursor.executemany('''
        INSERT INTO hayallah_info (category, subcategory, title, content, source)
        VALUES (?, ?, ?, ?, ?)
        ''', sample_data)
        print(f"✅ Inserted {len(sample_data)} sample records")
    else:
        print(f"ℹ️  Database already contains {count} records. Skipping sample data insertion.")
    
    conn.commit()
    conn.close()
    print("✅ Database created with sample data")

def reset_database():
    """إعادة تعيين قاعدة البيانات وحذف جميع البيانات"""
    import sys
    
    conn = sqlite3.connect('hayallah.db')
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM hayallah_info")
    conn.commit()
    conn.close()
    
    print("✅ تم حذف جميع البيانات من قاعدة البيانات")
    print("🔄 إعادة ملء قاعدة البيانات بالبيانات الجديدة...")
    setup_database()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--reset":
        confirm = input("⚠️  هذا سيحذف جميع البيانات الحالية. هل أنت متأكد؟ (yes/no): ")
        if confirm.lower() == "yes":
            reset_database()
        else:
            print("❌ تم إلغاء العملية")
    else:
        setup_database()
        print("\n💡 ملاحظة: استخدم 'python create_database.py --reset' لإعادة تعيين قاعدة البيانات")