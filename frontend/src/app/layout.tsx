import type { Metadata } from "next";
import "./globals.css";
import ChatWidget from "@/components/ChatWidget";

export const metadata: Metadata = {
  title: "TechNova - Cutting Edge Technology Solutions",
  description: "Explore the future with TechNova's innovative products and services.",
  keywords: "technology, innovation, products, solutions, tech-focused",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className="h-full antialiased scroll-smooth">
      <body className="min-h-full flex flex-col bg-white font-sans overflow-x-hidden">
        {children}
        <ChatWidget />
      </body>
    </html>
  );
}
