from fastapi import FastAPI,HTTPException
from datetime import date
from typing import List
from pydantic import BaseModel
import db_helper
app=FastAPI()
class Expense(BaseModel):
    amount:float
    category:str
    notes:str
class DateRange(BaseModel):
    start_date:date
    end_date:date
@app.get("/expenses/{expense_date}",response_model=List[Expense])
def get_expenses(expense_date:date):
    expenses=db_helper.fetch_date_records(expense_date)
    if expenses is None:
        raise HTTPException(status_code=500,detail="Failed to retreive expense from database")
    return expenses
@app.post("/expenses/{expense_date}")
def add_update_expenses(expense_date:date,expenses:List[Expense]):
    db_helper.delete_records(expense_date)
    for exp in expenses:
         new_expenses=db_helper.insert_records(expense_date,exp.amount,exp.category,exp.notes)
    return {"message": "expenses updated successfully"}
@app.post("/analytics_by_category/")
def get_analytics(date_range:DateRange):
    data=db_helper.fetch_exp_summary(date_range.start_date,date_range.end_date)
    if data is None:
        raise HTTPException(status_code=500,detail="Failed to retreive expense summary from database")
    total=sum([row['total'] for row in data])
    breakdown={}
    for row in data:
        percentage=(row['total']/total)*100 if total!=0 else 0
        breakdown[row['category']]={
            'total':row['total'],
            'percentage':percentage
        }
    return breakdown
@app.get("/analytics_by_month/")
def get_analytics_month():
    data = db_helper.fetch_monthly_summary()
    if data is None:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve monthly analytics"
        )
    return data
