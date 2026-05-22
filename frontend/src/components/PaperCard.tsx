
import type { Paper } from '../data/mockPapers';
import { FileText, Users, Calendar } from 'lucide-react';

export function PaperCard({ paper }: { paper: Paper }) {
  return (
    <div className="rounded-xl border border-border bg-card text-card-foreground shadow-sm p-6 flex flex-col gap-4">
      <div className="flex gap-3">
        <div className="p-2 bg-primary/10 rounded-lg h-fit">
          <FileText className="w-5 h-5 text-primary" />
        </div>
        <div>
          <h3 className="font-semibold text-lg leading-tight mb-2">{paper.title}</h3>

          <div className="flex flex-col gap-2 text-sm text-muted-foreground mb-4">
            <div className="flex items-center gap-2">
              <Users className="w-4 h-4" />
              <span>{paper.authors.join(', ')}</span>
            </div>
            <div className="flex items-center gap-2">
              <Calendar className="w-4 h-4" />
              <span>{paper.year}</span>
            </div>
          </div>

          <p className="text-sm line-clamp-3">
            {paper.abstract}
          </p>
        </div>
      </div>

      <div className="mt-auto pt-4 flex justify-end">
        <button className="text-sm font-medium text-primary hover:underline">
          Read Abstract &rarr;
        </button>
      </div>
    </div>
  );
}
