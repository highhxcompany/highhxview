import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "CodeVis AI — Algorithm Visualizer",
  description: "Visualize 88+ algorithms step-by-step. No AI APIs. Fully local.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ height: "100vh", overflow: "hidden" }}>{children}</body>
    </html>
  );
}
