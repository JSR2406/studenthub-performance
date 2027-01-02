import Link from 'next/link'
import { sampleCourses } from './sample-courses'

export default function Home() {
  return <main id="main" tabIndex={-1} className="wrap home">
    <section className="hero">
      <div>
        <p className="eyebrow"><span className="dot"/> A calmer academic workspace</p>
        <h1>Make space<br/>to <em>learn.</em></h1>
        <p className="lead">See your subjects in one place. Explore how a student workspace can organize courses and help you get oriented for a new term.</p>
        <div className="actions"><Link href="/dashboard" className="button">View sample dashboard <span aria-hidden="true">→</span></Link><Link href="/courses" className="text-link">Browse sample courses <span aria-hidden="true">→</span></Link></div>
        <p className="small-note">Explore without an account. This is a read-only, fictional preview.</p>
      </div>
      <div className="notebook" aria-label="Illustrative course planner showing the two fictional courses">
        <header><span>THE STUDY DESK</span><span>01 / PREVIEW</span></header>
        <div className="notebook-body"><span className="micro">YOUR SAMPLE TERM</span><h2>Everything in<br/>its place.</h2>
          {sampleCourses.map((course,index)=><div className="notebook-row" key={course.id}><span className={'letter letter-'+index}>{index+1}</span><div><strong>{course.title}</strong><small>{course.code} · {course.credits} credits</small></div><span aria-hidden="true">→</span></div>)}
          <div className="notebook-foot"><span><strong>{sampleCourses.length}</strong> fictional courses</span><span><strong>{sampleCourses.reduce((sum,c)=>sum+c.credits,0)}</strong> sample credits</span></div>
        </div>
      </div>
    </section>
    <section className="explore"><div><p className="eyebrow">EXPLORE THE WORKSPACE</p><h2>Start with the essentials.</h2></div><div className="explore-list">
      <Link href="/dashboard"><span className="number">01</span><div><h3>Get your bearings</h3><p>View the sample term and its fictional course summary.</p></div><span aria-hidden="true">→</span></Link>
      <Link href="/courses"><span className="number">02</span><div><h3>Find a course</h3><p>Browse and filter the fictional catalog by title or code.</p></div><span aria-hidden="true">→</span></Link>
      <div className="unavailable"><span className="number">03</span><div><h3>Personal study tools</h3><p>Private collaboration, enrollment and academic analytics are not available in this preview.</p></div><span className="micro">NOT ACTIVE</span></div>
    </div></section>
  </main>
}
