import liveCapture from '../../../test/fixtures/github/star-history.json';
import { officialDays } from './star-history.stage';

describe('officialDays', () => {
  it('실제 캡처(2026-11-30, anthropics/claude-code)를 일요일 시작 날짜로 펼친다', () => {
    const weeks = liveCapture.authed.body;
    // 주 합계가 days 합과 같아야 형식 가정(days[7] = 그 주의 일별 증가량)이 맞다
    for (const w of weeks)
      expect(w.days.reduce((a, b) => a + b, 0)).toBe(w.total);
    const days = officialDays(weeks, '2026-11-30');
    expect(days[0]).toEqual({ day: '2026-11-29', added: 125 }); // 이번 주(부분)도 응답에 포함
    expect(days.some((d) => d.day >= '2026-11-30')).toBe(false); // 당일 부분값 제외
  });

  it('일요일 시작 주를 날짜로 펼치고 asOf 당일 이후(부분값)는 버린다', () => {
    // 2026-11-22(일) 주: 일~토 = 22..28일
    const week = {
      week: Date.parse('2026-11-22T00:00:00Z') / 1000,
      total: 28,
      days: [1, 2, 3, 4, 5, 6, 7],
    };
    expect(officialDays([week], '2026-11-26')).toEqual([
      { day: '2026-11-22', added: 1 },
      { day: '2026-11-23', added: 2 },
      { day: '2026-11-24', added: 3 },
      { day: '2026-11-25', added: 4 },
    ]);
  });
});
