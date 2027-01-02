import type { Metadata } from 'next'
import Link from 'next/link'
import './globals.css'

export const metadata: Metadata = {
  title: 'StudentHub | Study with a clearer picture',
  description: 'Public synthetic reviewer preview of course organization. No student records.'
}
export default function RootLayout({children}: Readonly<{children: React.ReactNode}>) {
  return <html lang="en"><body>
    <a className="skip-link" href="#main">Skip to content</a>
    <header className="site-head"><div className="wrap head-inner">
      <Link className="brand" href="/"><img src="/icon.svg" width="36" height="36" alt="" />Student<span>Hub.</span></Link>
      <nav aria-label="Primary"><Link href="/dashboard">Dashboard</Link><Link href="/courses">Courses</Link></nav>
    </div></header>
    <aside role="note" className="review-note"><div className="wrap">Public synthetic preview <span>·</span> No real student records, enrollment, grades or personal data. Do not enter real academic information.</div></aside>
    {children}
    <footer className="site-foot"><div className="wrap"><strong>StudentHub.</strong><span>Reviewer workspace · Fictional course examples only.</span></div></footer>
  </body></html>
}
