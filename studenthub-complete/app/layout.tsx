import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'StudentHub | Synthetic reviewer preview',
  description: 'Public fictional course cards; no student records or grades'
}

export default function RootLayout({children}: Readonly<{children: React.ReactNode}>) {
  return (
    <html lang="en">
      <body>
        <aside role="note" className="border-b border-amber-300 bg-amber-50 p-3 text-center text-sm text-amber-950">
          Public synthetic preview • No real student records, enrollment, grades or personal data. Do not enter real academic information.
        </aside>
        {children}
      </body>
    </html>
  )
}
