export interface Paper {
  id: string;
  title: string;
  authors: string[];
  year: number;
  abstract: string;
  url?: string;
}

export const mockPapers: Paper[] = [
  {
    id: '1',
    title: 'Does the Stock Market Overreact?',
    authors: ['Werner F. M. De Bondt', 'Richard Thaler'],
    year: 1985,
    abstract: 'Research indicating that stock prices overreact to information, leading to contrarian investment strategies.',
  },
  {
    id: '2',
    title: 'Returns to Buying Winners and Selling Losers',
    authors: ['Narasimhan Jegadeesh', 'Sheridan Titman'],
    year: 1993,
    abstract: 'A seminal paper on momentum strategies, showing that strategies which buy stocks that have performed well in the past and sell stocks that have performed poorly in the past generate significant positive returns.',
  },
  {
    id: '3',
    title: 'Pairs Trading: Performance of a Qualifying Strategy',
    authors: ['Evan G. Gatev', 'William N. Goetzmann', 'K. Geert Rouwenhorst'],
    year: 2006,
    abstract: 'Analyzes the performance of pairs trading strategies in the US equity market over a long sample period.',
  }
];
