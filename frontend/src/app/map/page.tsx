import type { CSSProperties } from "react";

const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

type Incident = {
  id: number;
  mode: string;
  route_name: string | null;
  location: string;
  severity: string;
};

type IncidentResponse = {
  data: Incident[];
};

async function getIncidents(): Promise<Incident[]> {
  try {
    const response = await fetch(`${apiBaseUrl}/incidents?limit=12&offset=0`, {
      cache: "no-store"
    });
    if (!response.ok) {
      throw new Error("Unable to load incidents");
    }
    const body = (await response.json()) as IncidentResponse;
    return body.data;
  } catch {
    return [];
  }
}

export default async function MapPage() {
  const incidents = await getIncidents();

  return (
    <section style={styles.page}>
      <div>
        <h1 style={styles.title}>Network Map</h1>
        <p style={styles.subtitle}>A lightweight operational map placeholder for incident geography.</p>
      </div>

      <div style={styles.mapShell}>
        <div style={styles.mapCanvas}>
          <div style={{ ...styles.node, left: "18%", top: "36%", background: "#0f766e" }}>Rail</div>
          <div style={{ ...styles.node, left: "46%", top: "52%", background: "#2563eb" }}>Tube</div>
          <div style={{ ...styles.node, left: "72%", top: "30%", background: "#b45309" }}>Road</div>
          <div style={styles.lineOne} />
          <div style={styles.lineTwo} />
        </div>

        <aside style={styles.sidePanel}>
          <h2 style={styles.panelTitle}>Recent locations</h2>
          {incidents.length === 0 ? (
            <p style={styles.empty}>No persisted incidents to plot yet.</p>
          ) : (
            <div style={styles.locationList}>
              {incidents.map((incident) => (
                <div key={incident.id} style={styles.locationItem}>
                  <strong>{incident.location}</strong>
                  <span>
                    {incident.mode} · {incident.route_name ?? "route pending"} · {incident.severity}
                  </span>
                </div>
              ))}
            </div>
          )}
        </aside>
      </div>
    </section>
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
  mapShell: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 320px), 1fr))",
    gap: "16px"
  },
  mapCanvas: {
    position: "relative",
    minHeight: "460px",
    overflow: "hidden",
    background: "#e8eef4",
    border: "1px solid #cbd5e1",
    borderRadius: "8px"
  },
  node: {
    position: "absolute",
    color: "#ffffff",
    borderRadius: "6px",
    padding: "8px 10px",
    fontWeight: 800,
    zIndex: 2
  },
  lineOne: {
    position: "absolute",
    left: "20%",
    top: "42%",
    width: "52%",
    height: "4px",
    background: "#64748b",
    transform: "rotate(13deg)",
    transformOrigin: "left center"
  },
  lineTwo: {
    position: "absolute",
    left: "46%",
    top: "55%",
    width: "30%",
    height: "4px",
    background: "#64748b",
    transform: "rotate(-29deg)",
    transformOrigin: "left center"
  },
  sidePanel: {
    background: "#ffffff",
    border: "1px solid #d9dee7",
    borderRadius: "8px",
    padding: "16px",
    minWidth: 0
  },
  panelTitle: {
    margin: "0 0 14px",
    fontSize: "18px"
  },
  locationList: {
    display: "grid",
    gap: "10px"
  },
  locationItem: {
    display: "grid",
    gap: "4px",
    paddingBottom: "10px",
    borderBottom: "1px solid #eef2f7",
    fontSize: "14px"
  },
  empty: {
    color: "#64748b",
    margin: 0
  }
};
