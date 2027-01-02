'use client'
import { useState } from 'react'
import Link from 'next/link'
import { sampleCourses as courses } from '../sample-courses'

export default function Courses() {
  const [query,setQuery] = useState('')
  const filtered = courses.filter(course => (course.title+' '+course.code+' '+course.description+' '+course.instructor).toLowerCase().includes(query.trim().toLowerCase()))
  return <main id="main" tabIndex={-1} className="wrap workspace">
    <p className="eyebrow">THE STUDY DESK / CATALOG</p>
    <div className="workspace-head"><div><h1>Sample Courses</h1><p className="lead">Illustrative catalog only. No live course, roster or enrollment data is queried.</p></div><Link href="/dashboard" className="text-link">← Back to dashboard</Link></div>
    <div className="catalog-tools"><div className="search-field"><label htmlFor="course-filter">Filter fictional courses by title or code</label><input id="course-filter" type="search" value={query} onChange={e=>setQuery(e.target.value)} placeholder="Try DEMO-101" /></div><button type="button" className="text-link clear" onClick={()=>setQuery('')} disabled={!query}>Clear filter</button></div>
    <p role="status" className="result-count">{filtered.length} of {courses.length} sample courses</p>
    {filtered.length===0 ? <div className="empty"><h2>No matching examples</h2><p>Try another title or course code, or clear your filter.</p><button type="button" className="button" onClick={()=>setQuery('')}>Clear filter</button></div> :
    <div className="catalog-list">{filtered.map((course,index)=><article className="catalog-card" key={course.id}><div><span className="micro">{course.code} / FICTIONAL</span><h2>{course.title}</h2><p>{course.description}</p></div><span className={'letter letter-'+index}>{course.credits}<small>credits</small></span><dl><div><dt>Instructor</dt><dd>{course.instructor}</dd></div><div><dt>Term</dt><dd>{course.semester}</dd></div></dl></article>)}</div>}
  </main>
}
