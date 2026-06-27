import Link from "next/link";
import type { Metadata } from "next";
import type { CSSProperties, ReactNode } from "react";

export const metadata: Metadata = {
  title: "UK Transport Cause Analysis",
  description: "Operational dashboard for UK transport disruption analysis"
};

const navItems = [
  { href: "/", label: "Overview" },
  { href: "/incidents", label: "Incidents" },
  { href: "/analytics", label: "Analytics" },
  { href: "/map", label: "Map" }
];

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body style={styles.body}>
        <header style={styles.header}>
          <Link href="/" style={styles.brand}>
            UK Transport Cause Analysis
          </Link>
          <nav style={styles.nav} aria-label="Main navigation">
            {navItems.map((item) => (
              <Link key={item.href} href={item.href} style={styles.navLink}>
                {item.label}
              </Link>
            ))}
          </nav>
        </header>
        <main style={styles.main}>{children}</main>
      </body>
    </html>
  );
}

const styles: Record<string, CSSProperties> = {
  body: {
    margin: 0,
    background: "#f6f7f9",
    color: "#17202a",
    fontFamily:
      'Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'
  },
  header: {
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    gap: "24px",
    padding: "18px 32px",
    borderBottom: "1px solid #d9dee7",
    background: "#ffffff",
    position: "sticky",
    top: 0,
    zIndex: 10
  },
  brand: {
    color: "#17202a",
    fontSize: "18px",
    fontWeight: 700,
    textDecoration: "none"
  },
  nav: {
    display: "flex",
    flexWrap: "wrap",
    gap: "8px"
  },
  navLink: {
    color: "#314158",
    textDecoration: "none",
    fontSize: "14px",
    padding: "8px 10px",
    borderRadius: "6px"
  },
  main: {
    maxWidth: "1180px",
    margin: "0 auto",
    padding: "32px"
  }
};
