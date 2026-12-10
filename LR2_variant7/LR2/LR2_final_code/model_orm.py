from getpass import getpass
from sqlalchemy import create_engine, URL, MetaData, select
from sqlalchemy.orm import registry, relationship, Session
from sqlalchemy.exc import SQLAlchemyError

class Department: pass
class Employee: pass
class Position: pass
class Assignment: pass

def engine():
    return create_engine(URL.create('postgresql+psycopg', username='postgres', password=getpass('PostgreSQL password: '), host='localhost', port=5432, database='personnel_db'))

class Model:
    def __init__(self, db):
        self.db = db
        metadata = MetaData(schema='public')
        metadata.reflect(bind=db, only=['department','employee','position','assignment'])
        self.registry = registry(metadata=metadata)
        t = lambda name: metadata.tables['public.' + name]
        self.registry.map_imperatively(Department, t('department'), properties={'employees': relationship(Employee, back_populates='department')})
        self.registry.map_imperatively(Employee, t('employee'), properties={'department': relationship(Department, back_populates='employees'), 'assignments': relationship(Assignment, back_populates='employee')})
        self.registry.map_imperatively(Position, t('position'), properties={'assignments': relationship(Assignment, back_populates='position')})
        self.registry.map_imperatively(Assignment, t('assignment'), properties={'employee': relationship(Employee, back_populates='assignments'), 'position': relationship(Position, back_populates='assignments')})
    @staticmethod
    def row(e):
        return (e.employee_id,e.full_name,e.birth_date,e.phone,e.email,e.department_id)
    def get_employees(self, search=''):
        with Session(self.db) as s:
            return [self.row(e) for e in s.scalars(select(Employee).where(Employee.full_name.ilike('%'+search+'%')).order_by(Employee.employee_id))]
    def write(self, action):
        with Session(self.db) as s:
            try:
                result=action(s); s.commit(); return result
            except SQLAlchemyError:
                s.rollback(); raise
    def add_employee(self, employee_id, full_name, birth_date, phone, email, department_id):
        def action(s):
            e=Employee(full_name=full_name,birth_date=birth_date,phone=phone,email=email,department_id=department_id)
            s.add(e); s.flush(); return e.employee_id
        return self.write(action)
    def update_employee(self, employee_id, full_name):
        def action(s):
            e=s.get(Employee,employee_id)
            if e is None: return False
            e.full_name=full_name; return True
        return self.write(action)
    def delete_employee(self, employee_id):
        def action(s):
            e=s.get(Employee,employee_id)
            if e is None: return False
            s.delete(e); return True
        return self.write(action)
