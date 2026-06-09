interface HeaderProps {
  lastUpdate: Date | null;
  onRefresh: () => void;
  loading: boolean;
}

export function Header({ lastUpdate, onRefresh, loading }: HeaderProps) {
  return (
    <header className="flex items-center justify-between border-b border-space-600 bg-space-800/80 px-6 py-4 backdrop-blur">
      <div className="flex items-center gap-3">
        <div className="flex h-10 w-10 items-center justify-center rounded-lg bg-accent-cyan/10 text-2xl shadow-glow">
          🛰️
        </div>
        <div>
          <h1 className="text-lg font-bold tracking-wide text-white">
            OrbitGuard <span className="text-accent-cyan">AI</span>
          </h1>
          <p className="text-xs text-slate-400">
            Centro de Operações · Monitoramento Climático Satelital
          </p>
        </div>
      </div>

      <div className="flex items-center gap-4">
        <div className="text-right">
          <p className="text-[10px] uppercase tracking-wider text-slate-500">
            Última atualização
          </p>
          <p className="font-mono text-xs text-slate-300">
            {lastUpdate
              ? lastUpdate.toLocaleTimeString("pt-BR")
              : "—"}
          </p>
        </div>
        <button
          onClick={onRefresh}
          disabled={loading}
          className="flex items-center gap-2 rounded-lg border border-accent-cyan/40 bg-accent-cyan/10 px-4 py-2 text-sm font-medium text-accent-cyan transition hover:bg-accent-cyan/20 disabled:opacity-50"
        >
          <span className={loading ? "animate-spin" : ""}>↻</span>
          {loading ? "Atualizando" : "Atualizar"}
        </button>
      </div>
    </header>
  );
}
