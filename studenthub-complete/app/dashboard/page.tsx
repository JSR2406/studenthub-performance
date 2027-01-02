import Link from 'next/link'
import { sampleCourses as courses } from '../sample-courses'

export default function Dashboard() {
  const credits = courses.reduce((total,course)=>total+course.credits,0)
  return <main id="main" tabIndex={-1} className="wrap workspace">
    <p className="eyebrow">THE STUDY DESK / OVERVIEW</p>
    <div className="workspace-head"><div><h1>Sample Dashboard</h1><p className="lead">A fictional view of a term. No personal GPA, assignments or analytics are connected.</p></div><Link href="/courses" className="button">Browse courses <span aria-hidden="true">→</span></Link></div>
    <div className="overview">
      <article><p>Sample courses</p><strong>{courses.length}</strong><small>Illustrative catalog entries</small></article>
      <article><p>Sample credits</p><strong>{credits}</strong><small>Sum of fictional course credits</small></article>
      <article className="inactive"><p>Personal analytics</p><strong>—</strong><small>Not connected in this preview</small></article>
    </div>
    <section className="course-section"><div className="section-title"><div><p className="eyebrow">COURSES / SAMPLE TERM</p><h2>On your study desk</h2></div><Link href="/courses" className="text-link">See catalog →</Link></div>
    {courses.map((course,index)=><article className="course-row" key={course.id}><span className={'letter letter-'+index}>{course.code.split('-')[1]}</span><div><p className="micro">{course.code}</p><h3>{course.title}</h3><p>{course.instructor} · {course.semester}</p></div><span className="credit">{course.credits} credits</span></article>)}</section>
    <aside className="info"><strong>About this preview</strong><p>The displayed courses are fictional. Enrollment, real records, grade tracking and student collaboration are not exposed. No academic decisions can be made from these examples.</p></aside>
  </main>
}
