import { sampleCourses as courses } from '../sample-courses'

export default function Dashboard() {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <h1 className="text-3xl font-bold mb-6">Sample Dashboard</h1>
      <p className="mb-5 text-gray-600">Personal GPA, assignment records and study analytics are unavailable here. The cards below are fictional examples.</p>
      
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
