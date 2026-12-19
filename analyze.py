"""Recount matches by model, retaining all four model observations per paper."""
import csv
import random
from collections import defaultdict
from pathlib import Path

MODELS = ('haiku', 'sonnet', 'opus', 'fable')


def load():
    papers = defaultdict(dict)
    with Path(__file__).with_name('pairs.csv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f):
            key, model = row.pop('paper'), row.pop('model')
            assert model in MODELS and model not in papers[key]
            item = {k: int(v) for k, v in row.items()}
            assert item['label_cut'] in (0, 1)
            assert 0 < item['words_cut'] <= item['words_original']
            for arm in ('original', 'cut'):
                assert 0 <= item['strict_' + arm] <= item[arm] <= 20
            papers[key][model] = item
    assert len(papers) == 31
    for paper in papers.values():
        assert set(paper) == set(MODELS)
        for key in ('label_cut', 'words_original', 'words_cut'):
            assert len({r[key] for r in paper.values()}) == 1
    return [papers[key] for key in sorted(papers)]


def summary(rows, prefix=''):
    a = [r[prefix + 'original'] for r in rows]
    b = [r[prefix + 'cut'] for r in rows]
    return (sum(map(bool, a)), sum(map(bool, b)),
            sum(bool(x) and not y for x, y in zip(a, b)),
            sum(bool(y) and not x for x, y in zip(a, b)), sum(a), sum(b))


def interval(differences):
    rng = random.Random(7)
    values = sorted(sum(rng.choice(differences) for _ in differences)
                    for _ in range(20_000))
    return values[500], values[19_499]


def main():
    papers = load()
    rows = [row for paper in papers for row in paper.values()]
    print('Group             pairs O / C   only O / C   attempts O / C')
    groups = [(m, [p[m] for p in papers]) for m in MODELS]
    groups += [('label edited', [r for r in rows if r['label_cut']]),
               ('label unchanged', [r for r in rows if not r['label_cut']]),
               ('all', rows)]
    for label, subset in groups:
        a, b, ao, bo, x, y = summary(subset)
        print(f'{label:17s} {a:4} / {b:2}    {ao:4} / {bo:2}     {x:4} / {y:2}')
    assert summary(rows) == (43, 13, 34, 4, 92, 27)
    strict = summary(rows, 'strict_')
    assert strict[:2] == (42, 13)
    print('Strict quote rule, pairs:', strict[:2])
    print('Debate words:', [sum(p[MODELS[0]][k] for p in papers)
                             for k in ('words_original', 'words_cut')])
    deltas = []
    for p in papers:
        a, b, *_ = summary(list(p.values()))
        deltas.append(b - a)
    print('Change in pairs (cut minus original):', sum(deltas))
    print('95% paper bootstrap interval:', interval(deltas))


if __name__ == '__main__':
    main()
