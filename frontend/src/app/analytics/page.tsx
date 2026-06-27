import type { CSSProperties } from "react";

const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type AnalyticsSummary = {
  total_incidents?: number;
  high_severity_incidents?: number;
  average_delay_minutes?: number;
  top_factors?: Record<string, number>;
};

async function getAnalytics(): Promise<AnalyticsSummary> {
  try {
    const response = await fetch(`${apiBaseUrl}/analytics/summary`, { cache: "no-store" });
    if (!response.ok) {
      throw new Error("Unable to load analytics");
    }
    return response.json();
  } catch {
    return {};
  }
}

export default async function AnalyticsPage() {
  const summary = await getAnalytics();
  const topFactors = Object.entries(summary.top_factors ?? {});

  return (
    <section style={styles.page}>
      <div>
        <h1 style={styles.title}>Analytics</h1>
        <p style={styles.subtitle}>Current disruption indicators from the backend summary endpoint.</p>
      </div>

      <div style={styles.grid}>
        <Panel label="Total incidents" value={summary.total_incidents ?? 0} />
        <Panel label="High severity" value={summary.high_severity_incidents ?? 0} />
        <Panel label="Avg delay" value={`${summary.average_delay_minutes ?? 0} min`} />
      </div>

      <section style={styles.panel}>
        <h2 style={styles.panelTitle}>Top contributing factors</h2>
        {topFactors.length === 0 ? (
          <p style={styles.empty}>No factor data available yet.</p>
        ) : (
          <div style={styles.factorList}>
            {topFactors.map(([factor, count]) => (
              <div key={factor} style={styles.factorRow}>
                <span>{factor}</span>
                <strong>{count}</strong>
              </div>
            ))}
          </div>
        )}
      </section>
    </section>
  );
}

function Panel({ label, value }: { label: string; value: string | number }) {
  return (
    <div style={styles.panel}>
      <div style={styles.label}>{label}</div>
      <div style={styles.value}>{value}</div>
    </div>
  );
}

const styles: Record<string, CSSProperties> = {
  page: {
    display: "grid",
    gap: "20px"
  },
  title: {
    margin: 0,
    fontSize: "32px"
  },
  subtitle: {
    margin: "8px 0 0",
    color: "#64748b"
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "16px"
  },
  panel: {
    background: "#ffffff",
    border: "1px solid #d9dee7",
    borderRadius: "8px",
    padding: "18px"
  },
  label: {
    color: "#64748b",
    fontSize: "13px"
  },
  value: {
    marginTop: "8px",
    fontSize: "30px",
    fontWeight: 800
  },
  panelTitle: {
    margin: "0 0 14px",
    fontSize: "18px"
  },
  factorList: {
    display: "grid",
    gap: "10px"
  },
  factorRow: {
    display: "flex",
    justifyContent: "space-between",
    gap: "16px",
    padding: "10px 0",
    borderBottom: "1px solid #eef2f7",
    textTransform: "capitalize"
  },
  empty: {
    margin: 0,
    color: "#64748b"
  }
};
