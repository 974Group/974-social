#!/usr/bin/env python3
"""Best posting hours per weekday, from the last 56 full days (8 weeks) of Shopify data.

Usage: python3 tools/posting_times.py <file.json> <first of the 56 days, YYYY-MM-DD>
The file is the saved graphql_query result of four ShopifyQL queries (4 weeks each, LIMIT 1000):
  s1, s2: FROM sessions SHOW sessions WHERE referrer_name = 'instagram' GROUP BY day, hour_of_day SINCE .. UNTIL .. ORDER BY day, hour_of_day LIMIT 1000
  o1, o2: FROM sales SHOW orders GROUP BY day, hour_of_day SINCE .. UNTIL .. ORDER BY day, hour_of_day LIMIT 1000
For every hour the highest and lowest week are dropped, so one unusual day does not decide.
"steady" = in how many of the 8 weeks the 2-hour block is among that day's 4 best 2-hour blocks.
"last4" compares the block's share of the day: weeks 1-4 -> weeks 5-8.
"""
import json, sys, datetime as dt
import numpy as np
d = json.load(open(sys.argv[1]))
if isinstance(d, list): d = json.loads(d[0]['text'])
d = d['data']; d0 = dt.date.fromisoformat(sys.argv[2])
DAYS = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def cube(keys, col):
    M = np.zeros((8, 7, 24))
    for k in keys:
        assert not d[k]['parseErrors'], d[k]['parseErrors']
        rows = d[k]['tableData']['rows']; assert len(rows) < 1000, k + ' hit the row limit'
        for r in rows:
            i = (dt.date.fromisoformat(r['day'][:10]) - d0).days
            if 0 <= i < 56: M[i // 7, (d0 + dt.timedelta(i)).weekday(), int(r['hour_of_day'])] += float(r[col])
    assert (M.sum((1, 2)) > 0).all(), 'a week has no data'
    return M
for name, M in (('INSTAGRAM VISITS', cube(['s1','s2'],'sessions')), ('ORDERS', cube(['o1','o2'],'orders'))):
    print('==', name)
    for i, day in enumerate(DAYS):
        A = np.sort(M[:, i], 0)[1:-1].mean(0)
        R = {h: A[h] + A[h+1] for h in range(9, 23)}
        W = [{h: M[w, i, h] + M[w, i, h+1] for h in range(9, 23)} for w in range(8)]
        best = [sorted(x, key=lambda h: -x[h])[:4] for x in W]
        out = []
        for h in sorted(R, key=lambda h: -R[h])[:5]:
            sh = lambda a, b: 100 * M[a:b, i, h:h+2].sum() / max(M[a:b, i].sum(), 1)
            out.append(f'{h}-{h+2} avg {R[h]:.1f} steady {sum(h in b for b in best)}/8 last4 {sh(0,4):.0f}%->{sh(4,8):.0f}%')
        print(f'{day:9}', ' | '.join(out))
