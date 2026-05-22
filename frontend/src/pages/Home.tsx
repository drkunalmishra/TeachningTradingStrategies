
import { Link } from 'react-router-dom';
import { ArrowRight, BookOpen, Library, FileText, Microscope } from 'lucide-react';

export function Home() {
  const features = [
    {
      title: 'Strategy Library',
      description: 'Explore a vast collection of algorithmic trading strategies categorized by type, complexity, and backtestability.',
      icon: Library,
      path: '/strategies',
      color: 'text-blue-500',
      bg: 'bg-blue-500/10'
    },
    {
      title: 'Backtest Runner',
      description: 'Test strategies against historical market data with our powerful mock backtesting engine.',
      icon: Microscope,
      path: '/backtest',
      color: 'text-purple-500',
      bg: 'bg-purple-500/10'
    },
    {
      title: 'Research Papers',
      description: 'Dive deep into the academic foundations of modern quantitative finance and trading strategies.',
      icon: FileText,
      path: '/papers',
      color: 'text-green-500',
      bg: 'bg-green-500/10'
    },
    {
      title: 'Teaching Mode',
      description: 'Learn the principles of algorithmic trading step-by-step with interactive explanations.',
      icon: BookOpen,
      path: '/teaching',
      color: 'text-orange-500',
      bg: 'bg-orange-500/10'
    }
  ];

  return (
    <div className="flex flex-col gap-12 py-8">
      <section className="text-center space-y-6 max-w-3xl mx-auto mt-12">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-muted text-sm font-medium text-muted-foreground mb-4 border border-border">
          <span className="flex h-2 w-2 rounded-full bg-primary animate-pulse"></span>
          Quantitative Trading Research Platform
        </div>
        <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight">
          Learn, Test, and Compare <br className="hidden md:block" />
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary to-blue-600 dark:to-blue-400">
            Trading Strategies
          </span>
        </h1>
        <p className="text-lg md:text-xl text-muted-foreground leading-relaxed">
          An interactive laboratory designed to bridge the gap between academic finance theory and practical algorithmic trading implementation.
        </p>
        <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-4">
          <Link
            to="/strategies"
            className="w-full sm:w-auto inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring h-11 px-8 bg-primary text-primary-foreground hover:bg-primary/90 shadow-md"
          >
            Explore Library
          </Link>
          <Link
            to="/teaching"
            className="w-full sm:w-auto inline-flex items-center justify-center rounded-md text-sm font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring h-11 px-8 border border-input bg-background hover:bg-accent hover:text-accent-foreground"
          >
            Start Teaching Mode
          </Link>
        </div>
      </section>

      <section className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 mt-12">
        {features.map((feature) => (
          <div key={feature.title} className="group flex flex-col rounded-xl border border-border bg-card p-6 shadow-sm hover:shadow-md transition-all hover:border-primary/30">
            <div className={`w-12 h-12 rounded-lg ${feature.bg} flex items-center justify-center mb-4`}>
              <feature.icon className={`w-6 h-6 ${feature.color}`} />
            </div>
            <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
            <p className="text-sm text-muted-foreground flex-1 mb-6">
              {feature.description}
            </p>
            <Link
              to={feature.path}
              className="inline-flex items-center text-sm font-medium text-primary group-hover:underline mt-auto"
            >
              Explore <ArrowRight className="ml-1 w-4 h-4 transition-transform group-hover:translate-x-1" />
            </Link>
          </div>
        ))}
      </section>
    </div>
  );
}
