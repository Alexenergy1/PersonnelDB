from pathlib import Path
import os, json, statistics, platform
import psycopg, sqlalchemy
from sqlalchemy.engine import make_url
ROOT=Path(__file__).parent
queries=["SELECT * FROM lr2.employee_test WHERE to_tsvector('simple',name) @@ plainto_tsquery('simple','спеціаліст')", "SELECT * FROM lr2.employee_test WHERE hired BETWEEN DATE '2010-01-01' AND DATE '2010-01-07' ORDER BY hired", "SELECT hired,count(*),avg(salary) FROM lr2.employee_test WHERE hired BETWEEN DATE '2015-01-01' AND DATE '2015-02-01' GROUP BY hired ORDER BY hired", "SELECT count(*) FROM lr2.employee_test WHERE hired >= DATE '2000-01-01'", "SELECT avg(salary) FROM lr2.employee_test WHERE to_tsvector('simple',name) @@ plainto_tsquery('simple','працівник')"]
url=make_url(os.environ['DATABASE_URL']).set(drivername='postgresql')
with psycopg.connect(url.render_as_string(hide_password=False),autocommit=True) as c:
    def script(name): c.execute((ROOT/name).read_text(encoding='utf8'))
    script('schema.sql'); script('trigger.sql')
    c.execute('DROP INDEX IF EXISTS lr2.idx_employee_test_gin, lr2.idx_employee_test_brin')
    result={'postgresql':c.execute('SHOW server_version').fetchone()[0],'python':platform.python_version(),'sqlalchemy':sqlalchemy.__version__,'rows':c.execute('SELECT count(*) FROM lr2.employee_test').fetchone()[0]}
    for phase in ('before','after'):
        if phase=='after': script('indexes.sql')
        result[phase]=[]
        for q in queries:
            plans=[c.execute('EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON) '+q).fetchone()[0][0] for _ in range(3)]
            result[phase].append({'query':q,'median_ms':statistics.median(p['Execution Time'] for p in plans),'plans':plans,'sample':c.execute(q).fetchmany(5)})
    (ROOT/'results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=str),encoding='utf8')
    c.add_notice_handler(lambda d: print(d.message_primary))
    script('test_trigger.sql')
print('results.json saved')
