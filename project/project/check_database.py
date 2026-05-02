import sqlite3

# 连接到数据库
conn = sqlite3.connect('backend/app.db')
cursor = conn.cursor()

# 查询所有表
print("=== 数据库表列表 ===")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
for table in tables:
    print(f"- {table[0]}")

print("\n=== 表结构和数据 ===")
# 查询每个表的结构和数据
for table in tables:
    table_name = table[0]
    print(f"\n--- 表: {table_name} ---")
    
    # 查询表结构
    print("结构:")
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = cursor.fetchall()
    for column in columns:
        print(f"  {column[1]} ({column[2]}) - {'NOT NULL' if column[3] else 'NULL'}")
    
    # 查询表数据
    print("数据:")
    cursor.execute(f"SELECT * FROM {table_name};")
    rows = cursor.fetchall()
    
    if rows:
        # 打印表头
        column_names = [column[1] for column in columns]
        print("  " + " | ".join(column_names))
        print("  " + "-" * (sum(len(name) for name in column_names) + len(column_names) * 3 - 1))
        
        # 打印数据行
        for row in rows:
            print("  " + " | ".join(str(value) for value in row))
    else:
        print("  无数据")

# 关闭连接
conn.close()
