CREATE OR REPLACE FUNCTION lr2.guard_employee() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE n integer := 0; lim integer; r record;
 c CURSOR FOR SELECT id FROM lr2.employee WHERE department_id=NEW.department_id;
BEGIN
 IF TG_OP='INSERT' THEN
  NEW.name := trim(NEW.name);
  IF NEW.name='' THEN RAISE EXCEPTION 'Порожнє ім’я'; END IF;
  SELECT capacity INTO STRICT lim FROM lr2.department WHERE id=NEW.department_id FOR UPDATE;
  FOR r IN c LOOP n := n+1; END LOOP;
  IF n>=lim THEN RAISE EXCEPTION 'Відділ заповнений'; END IF;
  RETURN NEW;
 ELSIF TG_OP='DELETE' THEN
  IF OLD.protected THEN RAISE EXCEPTION 'Захищений працівник'; END IF;
  RETURN OLD;
 END IF;
 RETURN NULL;
EXCEPTION WHEN no_data_found THEN
 RAISE EXCEPTION 'Відділ не знайдено' USING ERRCODE='23503';
END; $$;
DROP TRIGGER IF EXISTS employee_guard ON lr2.employee;
CREATE TRIGGER employee_guard BEFORE INSERT OR DELETE ON lr2.employee FOR EACH ROW EXECUTE FUNCTION lr2.guard_employee();
