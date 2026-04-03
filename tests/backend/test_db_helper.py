from backend import db_helper
import pytest
def test_fetch_records_15aug():
    expenses=db_helper.fetch_date_records("2024-08-15")
    assert len(expenses)==1
    assert expenses[0]['amount']==10
    assert expenses[0]['category']=='Shopping'
    assert expenses[0]['notes']=='Bought potatoes'
def test_fetch_invalid_date():
    expenses=db_helper.fetch_date_records("2099-08-15")
    assert len(expenses)==0
def test_invalid_summary_range():
    summary=db_helper.fetch_exp_summary('2024-01-01','2024-06-01')
    assert len(summary)==0