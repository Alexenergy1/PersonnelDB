CREATE OR REPLACE FUNCTION public.lr2_employee_guard()
RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE
    assignment_cursor CURSOR FOR
        SELECT assignment_id FROM public.assignment
        WHERE employee_id = OLD.employee_id;
    aid integer;
BEGIN
    IF TG_OP = 'INSERT' THEN
        IF NEW.birth_date > CURRENT_DATE THEN
            RAISE EXCEPTION 'Invalid birth date';
        END IF;
        RETURN NEW;
    ELSIF TG_OP = 'DELETE' THEN
        OPEN assignment_cursor;
        FETCH assignment_cursor INTO aid;
        IF FOUND THEN
            CLOSE assignment_cursor;
            RAISE EXCEPTION 'Employee has assignments';
        END IF;
        CLOSE assignment_cursor;
        RETURN OLD;
    END IF;
    RETURN NULL;
EXCEPTION WHEN OTHERS THEN
    RAISE NOTICE 'Trigger error: %', SQLERRM;
    RAISE;
END;
$$;
DROP TRIGGER IF EXISTS trg_lr2_employee_guard ON public.employee;
CREATE TRIGGER trg_lr2_employee_guard
BEFORE INSERT OR DELETE ON public.employee
FOR EACH ROW EXECUTE FUNCTION public.lr2_employee_guard();