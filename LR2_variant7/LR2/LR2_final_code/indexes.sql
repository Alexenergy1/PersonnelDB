CREATE INDEX idx_lr2_employee_gin ON public.employee_test
USING GIN (to_tsvector('simple', full_name));
CREATE INDEX idx_lr2_employee_brin ON public.employee_test
USING BRIN (hire_date);
ANALYZE public.employee_test;