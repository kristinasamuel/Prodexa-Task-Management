import type { Metadata } from "next";
import { Inter } from "next/font/google";
import { ClerkProvider } from '@clerk/nextjs'
import "./globals.css";
import ClientHeader from './ClientHeader';
import Footer from './Footer';

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "Prodexa - Professional Task Management",
  description: "Organize, track, and complete your tasks efficiently with Prodexa's powerful task management platform",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <ClerkProvider>
      <html lang="en">
        <body className={inter.className}>
          <div className="min-h-screen flex flex-col">
            <ClientHeader />
            <main className="flex-grow">
              {children}
            </main>
            <Footer />
          </div>
        </body>
      </html>
    </ClerkProvider>
  );
}
