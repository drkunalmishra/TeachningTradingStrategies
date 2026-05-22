export interface ResearchPaper {
  id: string;
  title: string;
  authors: string[];
  publication_year: number;
  url?: string;
  abstract: string;
  key_findings: string[];
  related_strategies: string[];
}
