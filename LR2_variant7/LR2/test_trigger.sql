BEGIN;
DO $$ DECLARE d integer; e integer; BEGIN
 INSERT INTO lr2.department(name,capacity) VALUES ('Тест '||txid_current(),1) RETURNING id INTO d;
 INSERT INTO lr2.employee(name,department_id,hired,salary) VALUES ('  Тест  ',d,current_date,10000) RETURNING id INTO e;
 ASSERT (SELECT name FROM lr2.employee WHERE id=e)='Тест';
 RAISE NOTICE 'INSERT: нормалізація успішна';
 BEGIN
 INSERT INTO lr2.employee(name,department_id,hired,salary) VALUES ('Другий',d,current_date,10000);
 RAISE EXCEPTION 'TEST FAILED' USING ERRCODE='XX000';
 EXCEPTION WHEN raise_exception THEN RAISE NOTICE 'Ліміт: %',SQLERRM; END;
 DELETE FROM lr2.employee WHERE id=e;
 ASSERT NOT EXISTS(SELECT 1 FROM lr2.employee WHERE id=e);
 RAISE NOTICE 'DELETE: успішно';
 BEGIN
 INSERT INTO lr2.employee(name,department_id,hired,salary) VALUES ('Невідомий',-1,current_date,10000);
 RAISE EXCEPTION 'TEST FAILED' USING ERRCODE='XX000';
 EXCEPTION WHEN foreign_key_violation THEN RAISE NOTICE 'EXCEPTION: %',SQLERRM; END;
 INSERT INTO lr2.employee(name,department_id,hired,salary,protected) VALUES ('Захищений',d,current_date,10000,true) RETURNING id INTO e;
 BEGIN
 DELETE FROM lr2.employee WHERE id=e;
 RAISE EXCEPTION 'TEST FAILED' USING ERRCODE='XX000';
 EXCEPTION WHEN raise_exception THEN RAISE NOTICE 'DELETE заборонено: %',SQLERRM; END;
END $$;
ROLLBACK;
