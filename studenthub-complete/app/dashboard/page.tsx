'use client'

import { useEffect, useState } from 'react'
import { supabase } from '@/lib/supabase'

export default function Dashboard() {
  const [courses, setCourses] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchCourses() {
      const { data } = await supabase.from('courses').select('*')
      setCourses(data || [])
      setLoading(false)
    }
    fetchCourses()
  }, [])

  if (loading) return <div className="p-8">Loading...</div>

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <h1 className="text-3xl font-bold mb-6">Dashboard</h1>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {courses.map((course) => (
          <div key={course.id} className="bg-white rounded-lg shadow p-6">
            <h3 className="text-xl font-semibold mb-2">{course.code}</h3>
            <p className="text-gray-600 mb-2">{course.title}</p>
            <p className="text-sm text-gray-500">{course.instructor}</p>
            <p className="text-sm text-gray-500 mt-2">
              {course.credits} Credits • {course.semester}
            </p>
          </div>
        ))}
      </div>
    </div>
  )
}
