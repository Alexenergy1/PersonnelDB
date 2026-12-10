from datetime import date
from uuid import uuid4
from sqlalchemy import select, func, text
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from model_orm import Model, engine, Employee, Department

db=engine(); m=Model(db)
with Session(db) as s:
    did=s.scalar(select(Department.department_id).limit(1))
    print('PostgreSQL:',s.scalar(text('SELECT version()')))
if did is None: raise RuntimeError('No departments available')
name='LR2 Demo '+uuid4().hex[:8]
phone='050'+str(uuid4().int % 10000000).zfill(7)
email=uuid4().hex[:12]+'@example.com'
created=False
try:
    eid = m.add_employee(None,name,date(2000,1,1),phone,email,did); created=True
    print('CREATE:',eid)
    print('READ:',m.get_employees(name))
    assert m.update_employee(eid,name+' Updated')
    print('UPDATE:',m.get_employees(name))
    try:
        m.add_employee(None,name,None,phone,email,did)
    except IntegrityError as exc:
        print('ROLLBACK:',exc.orig.sqlstate, str(exc.orig))
    else: raise AssertionError('Expected integrity error')
    print('READ AFTER ROLLBACK:',m.get_employees(name))
finally:
    if created:
        print('DELETE:',m.delete_employee(eid))
        print('READ AFTER DELETE:',m.get_employees(name))
