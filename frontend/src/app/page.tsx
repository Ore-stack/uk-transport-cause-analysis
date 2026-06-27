import Link from "next/link";
import type { CSSProperties } from "react";

const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type HealthResponse = {
  status?: string;
  service?: string;
  version?: string;
  environment?: string;
};

async function getHealth(): Promise<HealthResponse | null> {
  try {
    const response = await fetch(`${apiBaseUrl}/health`, { cache: "no-store" });
    if (!response.ok) {
      return null;
    }
    return response.json();
  } catch {
    return null;
  }
}

export default async function HomePage() {
  const health = await getHealth();

  return (
    <section style={styles.page}>
      <div>
        <p style={styles.kicker}>DevOps Portfolio Dashboard</p>
        <h1 style={styles.title}>UK Transport Disruption & Cause Analysis</h1>
        <p style={styles.copy}>
          A small operational dashboard for ingesting transport signals, tracking incidents,
          and surfacing disruption causes across rail, tube, road, weather, and events.
        </p>
      </div>

      <div style={styles.grid}>
        <Metric label="Backend" value={health?.status ?? "offline"} detail={health?.service ?? apiBaseUrl} />
        <Metric label="Environment" value={health?.environment ?? "local"} detail="FastAPI + PostgreSQL" />
        <Metric label="Version" value={health?.version ?? "0.1.0"} detail="MVP starter" />
      </div>

      <div style={styles.actions}>
        <Link href="/incidents" style={styles.primaryButton}>
          View Incidents
        </Link>
        <Link href="/analytics" style={styles.secondaryButton}>
          Open Analytics
        </Link>
      </div>
    </section>
  );
}

function Metric({ label, value, detail }: { label: string; value: string; detail: string }) {
  return (
    <div style={styles.card}>
      <div style={styles.label}>{label}</div>
      <div style={styles.value}>{value}</div>
      <div style={styles.detail}>{detail}</div>
    </div>
  );
}

const styles: Record<string, CSSProperties> = {
  page: {
    display: "grid",
    gap: "28px"
  },
  kicker: {
    margin: "0 0 8px",
    color: "#0f766e",
    fontSize: "13px",
    fontWeight: 700,
    textTransform: "uppercase"
  },
  title: {
    margin: 0,
    maxWidth: "820px",
    fontSize: "42px",
    lineHeight: 1.1
  },
  copy: {
    maxWidth: "760px",
    color: "#526176",
    fontSize: "17px",
    lineHeight: 1.6
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))",
    gap: "16px"
  },
  card: {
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
    fontSize: "26px",
    fontWeight: 700,
    textTransform: "capitalize"
  },
  detail: {
    marginTop: "6px",
    color: "#64748b",
    fontSize: "14px"
  },
  actions: {
    display: "flex",
    flexWrap: "wrap",
    gap: "12px"
  },
  primaryButton: {
    background: "#0f766e",
    color: "#ffffff",
    borderRadius: "6px",
    padding: "11px 14px",
    textDecoration: "none",
    fontWeight: 700
  },
  secondaryButton: {
    background: "#ffffff",
    color: "#17202a",
    border: "1px solid #cbd5e1",
    borderRadius: "6px",
    padding: "10px 14px",
    textDecoration: "none",
    fontWeight: 700
  }
};
