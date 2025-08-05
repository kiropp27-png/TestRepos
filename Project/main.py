import psycopg2

try:
    conn = psycopg2.connect(
        dbname="testbd",
        user="postgres",
        password="Reman123",
        host="127.0.0.1",
        port="5432"
    )
    print("Подключение к базе данных успешно установлено")
except psycopg2.Error as e:
    print(f"Ошибка подключения к базе данных: {e}")


cur = conn.cursor()



try:
   cur.execute("SELECT * FROM public.user")
   rows = cur.fetchall()
   for row in rows:
       print(row)
except psycopg2.Error as e:
   print(f"Ошибка при выборке данных: {e}")





cur.close()
conn.close()
print("Соединение закрыто")