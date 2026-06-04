import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, user='postgres', password='0209',dbname='myduka')

cur = conn.cursor()

def get_products():
    cur.execute("select * from products")
    products_data = cur.fetchall()
    return products_data

def get_sales():
    cur.execute("select * from sales")
    sales_data = cur.fetchall()
    return sales_data

cur.execute("insert into products(name, buying_price, selling_price) values('fridge',45000,55000)")
conn.commit()
products= get_products()
print(products)

def insert_products(values):
    cur.execute("insert into products(name, buying_price,selling_price) values{values}")
    conn.commit()

product1 =('samsung phone', 3000, 4000)
product2 =('LG Tv', 6000, 7000)

# insert_products(product1)
# insert_products(product2)

def insert_products(values):
    cur.execute("insert into products(name, buying_price, selling_price) values(%s,%s,%s)",values)
    conn.commit()

product3=('book', 1200, 2000)
insert_products(product3)

def get_stock():
    cur.execute("select from stocks")
    stock_data = cur.fetchall()
    return stock_data
def insert_stock(values):
    cur.execute("insert into stock(name, buying_price,selling_price) values{values}")
    conn.commit()


# sales per day*
def sales_per_day():
    cur.execute("""
        select date(sales.created_at) as date, sum(sales.quantity * products.selling_price) as 
        total_sales from sales join products.id = sales.pid group by date;
    """)
    daily_sales = cur.fetchall()
    return daily_sales


# profit per day*
def profit_per_day():
    cur.execute("""
        select product.name as p_name, sum(sales.quantity * products.selling_price) as 
        total_sales from sales join products.id = sales.pid group by date;
    """)
    daily_profit = cur.fetchall()
    return daily_profit

# sales per products*
def sales_per_product():
    cur.execute(""" 
        select product.name as p_name, sum(sales.quantity * products.selling_price) as
        total_sales from products join sales.pid = products.id group by p_name;
    """)
    product_sales = cur.fetchall()
    return product_sales

#profit per products*
def profit_per_product():
    cur.execute("""
        select product.name as p_name, sum(sales.quantity * (products.selling_price-products.buying_price)) as 
                total_sales from products join sales on sales.pid = productss.id group by date;
    """)
    product_profit = cur.fetchall()
    return product_profit

