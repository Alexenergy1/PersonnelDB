from model_orm import Model, engine, Department
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from datetime import date
from uuid import uuid4
from decimal import Decimal
db=engine(); m=Model(db)
with Session(db) as s:
    d=Department(name='Demo '+str(uuid4()),capacity=5); s.add(d); s.flush(); did=d.id; s.commit()
e=m.add_employee('Демо',did,date.today(),Decimal('15000'))
print('CREATE',e,'READ',m.get_employees('Демо'))
assert m.update_employee(e,'Демо оновлено',Decimal('16000'))
print('UPDATE',m.get_employees('Демо оновлено'))
try: m.add_employee('Помилка',did,date.today(),Decimal('-1'))
except SQLAlchemyError as exc: print('ROLLBACK',type(exc).__name__)
else: raise AssertionError('Expected constraint error')
assert m.delete_employee(e)
print('DELETE',e)
with Session(db) as s:
    s.delete(s.get(Department,did)); s.commit()
