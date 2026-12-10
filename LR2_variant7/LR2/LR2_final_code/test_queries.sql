EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM public.employee_test WHERE to_tsvector('simple', full_name) @@ plainto_tsquery('simple', '1000');

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM public.employee_test WHERE hire_date = DATE '2020-01-02';

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM public.employee_test WHERE hire_date BETWEEN DATE '2024-01-01' AND DATE '2024-01-31';

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM public.employee_test WHERE to_tsvector('simple', full_name) @@ plainto_tsquery('simple', '50000');

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM public.employee_test WHERE to_tsvector('simple', full_name) @@ plainto_tsquery('simple', 'Employee');