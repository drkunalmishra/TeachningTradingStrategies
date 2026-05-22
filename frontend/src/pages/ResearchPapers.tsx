
import { mockPapers } from '../data/mockPapers';
import { PaperCard } from '../components/PaperCard';

export function ResearchPapers() {
  return (
    <div className="flex flex-col gap-8 max-w-5xl mx-auto">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">Research Papers</h1>
        <p className="text-muted-foreground">
          A curated collection of academic research that forms the foundation of many quantitative trading strategies.
        </p>
      </div>

      <div className="grid gap-6">
        {mockPapers.map(paper => (
          <PaperCard key={paper.id} paper={paper} />
        ))}
      </div>
    </div>
  );
}
