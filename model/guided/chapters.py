# SPDX-License-Identifier: GPL-3.0-or-later
"""Translate native camera markers to MP4 chapter ranges without cutting the take."""

import pathway as p
from dataclasses import dataclass


@dataclass
class Chapter:
    key: str
    name: str
    first: int
    last: int

    @property
    def count(self):
        return self.last - self.first + 1


FPS = p.FPS
total = p.END - p.START + 1
edges = [p.at(t) - p.START for t, _ in p.stops] + [total]
takes = [
    Chapter('J%02d' % (j + 1), label, edges[j] + 1, edges[j + 1]) for j, (t, label) in enumerate(p.stops)
]


def shot(n):
    return next(t for t in takes if t.first <= n <= t.last)


assert len(takes) == 16 and all(t.first <= t.last for t in takes)


# Identical frames are valid only in the tripods at the start and end.
def held(n):
    if n < 2:
        return False
    return p.sample(p.START + n - 1) == p.sample(p.START + n - 2)


def captions(cap):
    # Captions lead the marked viewpoint slightly. A short closing label gets
    # its own time slot after the 05-seat composition.
    for i, take in enumerate(takes):
        a, b = take.first - 1, take.last
        if i == 0:
            cap(3, 74, '二楼 204  /  课后    ·    模型漫游')
        elif i == 15:
            cap(total - 35, total - 2, '301  /  抬头看黑板')
        else:
            name = [
                '',
                '从数学教室的后门离开',
                '二楼南廊',
                '从外廊望向广场',
                '经过 203 教室',
                '西内梯入口',
                '第一跑  /  11 级',
                '半层平台',
                '第二跑  /  11 级',
                '三楼南廊',
                '经过 302 教室',
                '301 教室后门',
                '沿后排走入教室',
                '语文课  /  曹操《短歌行》',
                '第 05 席的课本',
            ][i]
            cap(a - 10, min(b - 17, a + 49), name)


if __name__ == '__main__':
    print([(t.key, t.first, t.last, t.name) for t in takes])
    sequence = []
    captions(lambda a, b, x: sequence.append((a, b, x)))
    print(sequence)
    assert all(a < b <= c < d for (a, b, _), (c, d, _) in zip(sequence, sequence[1:]))
    print(sum(held(n) for n in range(1, total + 1)), 'hold transitions')
