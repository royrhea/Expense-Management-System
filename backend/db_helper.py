import mysql.connector
from contextlib import contextmanager
from logging_set_up import setup_logger
logger=setup_logger("db_helper")
@contextmanager
def get_db_con_cursor(commit=False):
    connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="expense_manager"
    )
    if connection.is_connected():
        print("connection successful")
    else:
        print("connection failed")
    cursor=connection.cursor(dictionary=True)
    yield cursor
    connection.commit()
    cursor.close()
    connection.close()
def fetch_records():
    with get_db_con_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses")
        expense=cursor.fetchall()
        for exp in expense:
            print(exp)
def fetch_date_records(exp_date):
    logger.info(f"fetch_expenses_for_date called with {exp_date}")
    with get_db_con_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date=%s",(exp_date,))
        expense=cursor.fetchall()
    return expense
def insert_records(exp_date,amount,category,notes):
    logger.info(f"insert_expense called with {exp_date}, amount:{amount},category:{category},notes:{notes}")
    with get_db_con_cursor(commit=True) as cursor:
        cursor.execute("insert into expenses(expense_date,amount,category,notes) values (%s,%s,%s,%s)",(exp_date,amount,category,notes))
def delete_records(exp_date):
    logger.info(f"delete_expenses_for_date called with {exp_date}")
    with get_db_con_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date=%s",(exp_date,))
def fetch_exp_summary(start_date,end_date):
    logger.info(f"fetch_exp_summary called with start:{start_date} and end:{end_date}")
    with get_db_con_cursor(commit=True) as cursor:
        cursor.execute("SELECT category,sum(amount) as total FROM expense_manager.expenses where expense_date between %s and %s GROUP BY category;",(start_date,end_date))
        data=cursor.fetchall()
    return data
def fetch_monthly_summary():
    logger.info("fetch_monthly_summary called")
    with get_db_con_cursor(commit=True) as cursor:
        cursor.execute(
            """
            SELECT DATE_FORMAT(expense_date, '%Y-%m') AS month,
                SUM(amount) AS total
            FROM expense_manager.expenses
            GROUP BY month
            ORDER BY month;
            """
        )
        data = cursor.fetchall()
    return data
if __name__=='__main__':
    summary=fetch_exp_summary("2024-08-01","2024-08-03")
    for exp in summary:
        print(exp)
    