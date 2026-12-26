import sqlite3

conn=sqlite3.connect("orders.db")
cursor=conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS orders
                (orderid TEXT PRIMARY KEY,
                   customerid TEXT NOT NULL, product TEXT NOT NULL,
                   amount REAL, orderdate TEXT DEFAULT (datetime('now')), 
                   deliverydate TEXT DEFAULT (datetime('now')), status TEXT, 
                   paymentstatus TEXT, refundstatus TEXT)""") 

conn.commit()

cursor.execute("""INSERT INTO orders VALUES ("NT1001","C024","Keyboard",43.49,"2026-11-18","2026-11-21","Delivered","Paid","Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1002", "C002", "Keyboard", 134.73, "2026-12-05", "2026-12-10", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1003", "C018", "Headphones", 68.73, "2026-11-15", "2026-11-17", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1004", "C015", "Mouse", 77.27, "2026-12-15", "2026-12-18", "Delivered", "Paid", "Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1005", "C023", "External SSD", 114.50, "2026-11-01", "", "Processing", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1006", "C004", "Microphone", 114.43, "2026-11-10", "2026-11-14", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1007", "C026", "Keyboard", 93.18, "2026-11-23", "", "Processing", "Pending", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1008", "C003", "Headphones", 195.94, "2026-12-05", "2026-12-10", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1009", "C019", "Laptop Stand", 34.65, "2026-12-11", "2026-12-15", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1010", "C003", "Mouse", 76.36, "2026-11-03", "2026-11-07", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1011", "C027", "Mouse", 89.31, "2026-11-25", "2026-12-02", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1012", "C023", "USB-C Hub", 35.56, "2026-11-23", "2026-11-27", "Delivered", "Paid", "Approved")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1013", "C006", "Keyboard", 125.27, "2026-11-11", "2026-11-14", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1014", "C022", "Speakers", 96.91, "2026-12-11", "2026-12-14", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1015", "C026", "USB-C Hub", 79.78, "2026-12-20", "2026-12-22", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1016", "C029", "USB-C Hub", 51.07, "2026-11-05", "2026-11-11", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1017", "C015", "USB-C Hub", 38.81, "2026-12-02", "2026-12-09", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1018", "C009", "Monitor", 228.00, "2026-11-16", "2026-11-22", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1019", "C005", "External SSD", 138.54, "2026-12-08", "2026-12-11", "Delivered", "Paid", "Rejected")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1020", "C005", "Laptop Stand", 44.67, "2026-12-19", "2026-12-21", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1021", "C013", "Monitor", 423.06, "2026-11-28", "2026-12-03", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1022", "C028", "External SSD", 229.37, "2026-12-04", "2026-12-10", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1023", "C025", "Headphones", 186.05, "2026-11-08", "2026-11-14", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1024", "C006", "Webcam", 122.22, "2026-11-22", "2026-11-27", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1025", "C017", "Speakers", 40.48, "2026-12-17", "", "Processing", "Pending", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1026", "C027", "Monitor", 317.83, "2026-11-07", "", "Processing", "Pending", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1027", "C018", "Laptop Stand", 50.44, "2026-11-10", "2026-11-13", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1028", "C004", "Laptop Stand", 65.91, "2026-12-09", "2026-12-11", "Delivered", "Refunded", "Refunded")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1029", "C002", "USB-C Hub", 82.11, "2026-12-24", "", "Processing", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1030", "C027", "Mouse", 90.23, "2026-11-06", "2026-11-11", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1031", "C022", "Keyboard", 176.91, "2026-12-05", "", "Processing", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1032", "C014", "Speakers", 182.02, "2026-11-11", "2026-11-17", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1033", "C023", "Mouse", 94.30, "2026-12-19", "2026-12-22", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1034", "C029", "Webcam", 77.87, "2026-12-13", "2026-12-18", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1035", "C001", "Laptop Stand", 42.56, "2026-11-16", "2026-11-20", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1036", "C023", "External SSD", 158.62, "2026-12-08", "2026-12-10", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1037", "C017", "Headphones", 95.78, "2026-11-03", "", "Processing", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1038", "C024", "Mouse", 42.27, "2026-12-02", "2026-12-05", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1039", "C007", "External SSD", 162.18, "2026-11-16", "", "Processing", "Pending", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1040", "C015", "Keyboard", 53.56, "2026-11-28", "2026-12-03", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1041", "C024", "Headphones", 184.66, "2026-12-12", "2026-12-17", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1042", "C018", "USB-C Hub", 77.03, "2026-11-07", "2026-11-10", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1043", "C028", "Speakers", 61.02, "2026-11-12", "2026-11-15", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1044", "C021", "Keyboard", 102.03, "2026-12-25", "2026-12-27", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1045", "C006", "Laptop Stand", 61.79, "2026-11-06", "", "Cancelled", "Refunded", "Refunded")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1046", "C006", "Microphone", 137.69, "2026-11-14", "", "Processing", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1047", "C010", "Microphone", 60.33, "2026-11-25", "2026-11-30", "Delivered", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1048", "C005", "Microphone", 171.44, "2026-12-17", "", "Cancelled", "Not Charged", "Not Applicable")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1049", "C002", "Mouse", 43.73, "2026-11-04", "2026-11-10", "Shipped", "Paid", "Not Requested")""")
cursor.execute("""INSERT INTO orders VALUES ("NT1050", "C006", "USB-C Hub", 28.71, "2026-12-08", "2026-12-14", "Delivered", "Paid", "Not Requested")""")
conn.commit()

cursor.execute("""CREATE TABLE refund (refund_id TEXT PRIMARY KEY,
               orderid TEXT NOT NULL, amount REAL, reason TEXT, status TEXT,
              FOREIGN KEY (orderid) REFERENCES orders(orderid))""")
conn.commit()

cursor.execute("""INSERT INTO refund VALUES("RF001", "NT1004", 77.27, "Customer received a damaged mouse", "Requested")""")
cursor.execute("""INSERT INTO refund VALUES("RF002", "NT1012", 35.56, "Customer received an incorrect product", "Approved")""")
cursor.execute("""INSERT INTO refund VALUES("RF003", "NT1019", 138.54, "Customer reported a product defect", "Rejected")""")
cursor.execute("""INSERT INTO refund VALUES("RF004", "NT1028", 65.91, "Customer requested a refund due to dissatisfaction", "Refunded")""")
cursor.execute("""INSERT INTO refund VALUES("RF005", "NT1045", 61.79, "Order cancelled and payment refunded", "Refunded")""")

conn.commit()

