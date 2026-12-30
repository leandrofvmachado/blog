# Self-check for check.py's timeline rules.   python3 test_check.py
from check import still_errors, timeline_errors

tl = lambda *ts: [{'slide': 1, 'step': i, 't': t} for i, t in enumerate(ts)]
ok = tl(0, 4, 8)
cfg = {'answer': '1.1'}
one = lambda errs, word: len(errs) == 1 and word in errs[0]

assert timeline_errors(ok, ok, 10, cfg) == []
assert one(timeline_errors(tl(0, 4, 4), ok, 10, cfg), 'not after')
assert one(timeline_errors(ok, ok[:2], 10, cfg), 'steps differ')
assert one(timeline_errors(ok, ok, 7, cfg), 'past the end')
long = tl(0, 4, 12)
assert one(timeline_errors(long, long, 20, cfg), '8.0 s')
assert timeline_errors(long, long, 20, {**cfg, 'allow': {'1.1': 'clip plays alone'}}) == []
assert one(timeline_errors(long, long, 20, {**cfg, 'allow': {'1.1': ' '}}), '8.0 s')      # a reason is required
assert timeline_errors(long, long, 20, {}, doc=True) == []                                # 9 s limit, no answer rule
assert one(timeline_errors(tl(0, 10), tl(0, 10), 20, {}, doc=True), 'limit 9')
assert one(timeline_errors(ok, ok, 10, {}), 'answer')
late = tl(*range(0, 200, 4))
assert one(timeline_errors(late, late, 210, {'answer': '1.45'}), 'must be before')
assert timeline_errors([], [], 10, cfg) == ['timeline is empty']
words = [{'slide': 6, 'text': 'Esse vídeo'}]
assert one(still_errors(words, {}), 'slide 6')
assert one(still_errors(words, {'still': {'6': ' '}}), 'slide 6')      # a reason is required
assert still_errors(words, {'still': {'6': 'pause'}}) == [] == still_errors([], {})
print('check ok')
