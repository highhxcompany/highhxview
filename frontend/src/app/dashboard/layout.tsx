import Sidebar from "@/components/layout/Sidebar";
export default function DashboardLayout({ children }: { children: React.ReactNode }) {
  return (
    <div style={{ display: "flex", height: "100vh", overflow: "hidden", background: "#080B14" }}>
      <Sidebar />
      <main style={{ flex: 1, overflow: "hidden" }}>{children}</main>
    </div>
  );
}
