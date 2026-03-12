import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "QazaqSpeak",
  description: "Learn real-life Kazakh as an Uzbek speaker",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
