import { sampleCourses as courses } from '../sample-courses'

export default function Courses() {
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <h1 className="text-3xl font-bold mb-6">Sample Courses</h1>
      <p className="mb-5 text-gray-600">Illustrative catalog only. No live course, roster or enrollment data is queried.</p>
      
      <div className="space-y-4">
        {courses.map((course) => (
          <div key={course.id} className="bg-white rounded-lg shadow p-6">
            <div className="flex justify-between items-start">
              <div>
                <h2 className="text-2xl font-semibold">{course.title}</h2>
                <p className="text-gray-600 mt-2">{course.code}</p>
                <p className="text-gray-700 mt-2">{course.description}</p>
              </div>
              <div className="text-right">
                <p className="text-sm text-gray-500">Instructor</p>
                <p className="font-medium">{course.instructor}</p>
              </div>
            </div>
            <div className="flex gap-4 mt-4 text-sm text-gray-600">
              <span>📚 {course.credits} Credits</span>
              <span>📅 {course.semester}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
