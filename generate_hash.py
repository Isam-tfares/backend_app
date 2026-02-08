import bcrypt
import pymysql

def generate_hash(password):
    """Generate bcrypt hash"""
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

# Generate hash for "password123"
password = "password123"
password_hash = generate_hash(password)

print("="*70)
print(f"Password: {password}")
print(f"Hash: {password_hash}")
print("="*70)

# Test the hash immediately
print("\n🧪 Testing hash...")
test_result = bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
print(f"✅ Hash works: {test_result}\n")

# Connect to database and update
try:
    print("🔌 Connecting to database...")
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='LGC',
        charset='utf8mb4'
    )
    
    cursor = connection.cursor()
    
    print("📝 Updating passwords in database...")
    
    # Update each user individually
    users = [
        ('admin', 1),
        ('supervisor1', 2),
        ('tech1', 3),
        ('reception1', 4)
    ]
    
    for username, role_id in users:
        # Generate unique hash for each user (even though password is same)
        user_hash = generate_hash(password)
        
        sql = "UPDATE Personnel SET password = %s WHERE username = %s"
        cursor.execute(sql, (user_hash, username))
        print(f"  ✅ Updated {username}")
    
    connection.commit()
    
    print(f"\n✅ Successfully updated {len(users)} users")
    
    # Verify the data
    print("\n📋 Verifying database...")
    cursor.execute("""
        SELECT p.username, p.password, r.role_name, p.is_active 
        FROM Personnel p 
        INNER JOIN Roles r ON p.role_type = r.id
    """)
    
    results = cursor.fetchall()
    
    print("\nCurrent users:")
    for row in results:
        username, pwd_hash, role_name, is_active = row
        print(f"  - {username:15} | Role: {role_name:15} | Active: {is_active} | Hash: {pwd_hash[:30]}...")
    
    # Test password verification
    print("\n🧪 Testing password verification from database...")
    for row in results:
        username, pwd_hash, _, _ = row
        is_valid = bcrypt.checkpw(password.encode('utf-8'), pwd_hash.encode('utf-8'))
        status = "✅" if is_valid else "❌"
        print(f"  {status} {username}: password verification {'SUCCESS' if is_valid else 'FAILED'}")
    
    cursor.close()
    connection.close()
    
    print("\n" + "="*70)
    print("✅ All done! You can now login with:")
    print("   Username: admin (or supervisor1, tech1, reception1)")
    print("   Password: password123")
    print("="*70)
    
except pymysql.Error as e:
    print(f"\n❌ Database Error: {e}")
    print("\nMake sure:")
    print("  - MySQL is running")
    print("  - Database 'LGC' exists")
    print("  - Tables 'Personnel' and 'Roles' exist")
except Exception as e:
    print(f"\n❌ Error: {e}")