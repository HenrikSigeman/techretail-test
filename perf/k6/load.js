// Lasttest av produktsöket (lektion 6).
//
// Kör mot den lokala butiken – aldrig mot system du inte äger.
//   make k6        Black Friday-last enligt TR-19: 200 samtidiga användare
//   make k6-rok    röktest: en användare, tio anrop (samma som i CI)
//   k6 run -e PROFIL=normal perf/k6/load.js    normal last: 40 användare
//
// TODO (lektion 6): Lägg in TechRetails prestandabudget som thresholds i options nedan:
//   svarstid p95 under 500 ms, p99 under 1 000 ms, andel fel under 1 %.
//   Se https://grafana.com/docs/k6/latest/using-k6/thresholds/
// Kör sedan  make k6  och skriv din tolkning i perf/k6/tolkning.md.

import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'http://127.0.0.1:8000';

const PROFILES = {
  rok: { vus: 1, iterations: 10 },
  normal: { stages: [{ duration: '10s', target: 40 }, { duration: '20s', target: 40 }, { duration: '5s', target: 0 }] },
  blackfriday: { stages: [{ duration: '10s', target: 200 }, { duration: '20s', target: 200 }, { duration: '5s', target: 0 }] },
};

export const options = { 
  ...PROFILES[__ENV.PROFIL || 'blackfriday'], 
  thresholds: { 
    http_req_duration: ['p(95)<500', 'p(99)<1000'], 
    http_req_failed: ['rate<0.01'], 
  }, 
  summaryTrendStats: ['avg', 'min', 'med', 'max', 'p(90)', 'p(95)', 'p(99)'], 
};

// Så söker kunderna: hela sortimentet, en kategori eller fritext.
const SEARCHES = ['', '', 'category=verktyg', 'category=el-belysning', 'q=smart'];

export default function () {
  const search = SEARCHES[Math.floor(Math.random() * SEARCHES.length)];
  const res = http.get(`${BASE_URL}/api/products?${search}`, { tags: { name: 'produktsok' } });
  check(res, {
    'status är 200': (r) => r.status === 200,
    'svaret har produkter': (r) => r.json('count') > 0,
  });
  sleep(0.5);
}
