CREATE INDEX IF NOT EXISTS idx_employee_test_gin ON lr2.employee_test USING gin(to_tsvector('simple',name));
CREATE INDEX IF NOT EXISTS idx_employee_test_brin ON lr2.employee_test USING brin(hired) WITH (pages_per_range=16);
ANALYZE lr2.employee_test;
