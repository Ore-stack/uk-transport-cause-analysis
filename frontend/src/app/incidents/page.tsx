import type { CSSProperties, ReactNode } from "react";

const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type Incident = {
  id: number;
  mode: string;
  route_name: string | null;
  location: string;
  severity: string;
  description: string;
  observed_at: string;
};

type IncidentResponse = {
  total: number;
  limit: number;
  offset: number;
  data: Incident[];
};

async function getIncidents(): Promise<IncidentResponse> {
  try {
    const response = await fetch(`${apiBaseUrl}/incidents?limit=25&offset=0`, {
      cache: "no-store"
    });
    if (!response.ok) {
      throw new Error("Unable to load incidents");
    }
    return response.json();
  } catch {
    return { total: 0, limit: 25, offset: 0, data: [] };
  }
}

export default async function IncidentsPage() {
  const incidents = await getIncidents();

  return (
    <section style={styles.page}>
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>Incidents</h1>
          <p style={styles.subtitle}>Latest persisted transport disruptions from the API.</p>
        </div>
        <div style={styles.count}>{incidents.total} total</div>
      </div>

      <div style={styles.tableShell}>
        <table style={styles.table}>
          <thead>
            <tr>
              <Th>Severity</Th>
              <Th>Mode</Th>
              <Th>Route</Th>
              <Th>Location</Th>
              <Th>Observed</Th>
            </tr>
          </thead>
          <tbody>
            {incidents.data.length === 0 ? (
              <tr>
                <td colSpan={5} style={styles.empty}>
                  No incidents found. Run ingestion or seed sample incidents.
                </td>
              </tr>
            ) : (
              incidents.data.map((incident) => (
                <tr key={incident.id}>
                  <td style={styles.td}>
                    <span style={{ ...styles.badge, ...severityStyle(incident.severity) }}>
                      {incident.severity}
                    </span>
                  </td>
                  <td style={styles.td}>{incident.mode}</td>
                  <td style={styles.td}>{incident.route_name ?? "Unassigned"}</td>
                  <td style={styles.td}>{incident.location}</td>
                  <td style={styles.td}>{formatDate(incident.observed_at)}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </section>
  );
}

function Th({ children }: { children: ReactNode }) {
  return <th style={styles.th}>{children}</th>;
}

function formatDate(value: string) {
  return new Intl.DateTimeFormat("en-GB", {
    dateStyle: "medium",
    timeStyle: "short"
  }).format(new Date(value));
}

function severityStyle(severity: string): CSSProperties {
  if (severity === "high") {
    return { background: "#fee2e2", color: "#991b1b" };
  }
  if (severity === "medium") {
    return { background: "#fef3c7", color: "#92400e" };
  }
  return { background: "#dcfce7", color: "#166534" };
}

const styles: Record<string, CSSProperties> = {
  page: {
    display: "grid",
    gap: "20px"
  },
  header: {
    display: "flex",
    alignItems: "end",
    justifyContent: "space-between",
    gap: "16px"
  },
  title: {
    margin: 0,
    fontSize: "32px"
  },
  subtitle: {
    margin: "8px 0 0",
    color: "#64748b"
  },
  count: {
    background: "#17202a",
    color: "#ffffff",
    borderRadius: "6px",
    padding: "8px 10px",
    fontSize: "14px",
    fontWeight: 700
  },
  tableShell: {
    overflowX: "auto",
    background: "#ffffff",
    border: "1px solid #d9dee7",
    borderRadius: "8px"
  },
  table: {
    width: "100%",
    borderCollapse: "collapse",
    minWidth: "760px"
  },
  th: {
    textAlign: "left",
    padding: "12px 14px",
    color: "#526176",
    fontSize: "13px",
    borderBottom: "1px solid #d9dee7"
  },
  td: {
    padding: "14px",
    borderBottom: "1px solid #eef2f7",
    fontSize: "14px"
  },
  badge: {
    display: "inline-block",
    minWidth: "64px",
    borderRadius: "6px",
    padding: "4px 8px",
    textAlign: "center",
    fontSize: "12px",
    fontWeight: 700,
    textTransform: "capitalize"
  },
  empty: {
    padding: "28px 14px",
    color: "#64748b",
    textAlign: "center"
  }
};
