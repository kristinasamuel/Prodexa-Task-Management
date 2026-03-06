import Link from 'next/link';

export default function Home() {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <div className="relative overflow-hidden bg-gradient-to-br from-gray-50 via-slate-50 to-zinc-50">
        <div className="max-w-7xl mx-auto py-20 px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <div className="inline-flex items-center px-4 py-2 rounded-full bg-emerald-100 text-emerald-700 text-sm font-medium mb-6">
              <span className="flex h-2 w-2 rounded-full bg-emerald-600 mr-2 animate-pulse"></span>
              AI-Powered Task Management
            </div>
            <h1 className="text-4xl tracking-tight font-extrabold text-gray-900 sm:text-5xl md:text-6xl">
              <span className="block">Organize Your Work</span>
              <span className="block bg-gradient-to-r from-emerald-600 to-teal-600 bg-clip-text text-transparent">with Prodexa</span>
            </h1>
            <p className="mt-6 text-base text-gray-600 sm:mt-8 sm:text-lg sm:max-w-3xl sm:mx-auto">
              Boost your productivity with intelligent task management. Track, organize, and complete your tasks efficiently with AI-powered insights.
            </p>
            <div className="mt-10 flex flex-row justify-center gap-2 w-full max-w-sm mx-auto sm:max-w-none">
              <Link
                href="/signup"
                className="flex-1 sm:flex-none flex items-center justify-center px-4 sm:px-8 py-2.5 sm:py-4 border border-transparent text-xs sm:text-base font-medium rounded-lg sm:rounded-xl text-white bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-700 hover:to-teal-700 md:py-4 md:text-lg md:px-10 transition-all duration-300 shadow-lg hover:shadow-xl"
              >
                Get Started Free
              </Link>
              <Link
                href="/login"
                className="flex-1 sm:flex-none flex items-center justify-center px-4 sm:px-8 py-2.5 sm:py-4 border-2 border-emerald-600 text-xs sm:text-base font-medium rounded-lg sm:rounded-xl text-emerald-600 bg-white hover:bg-emerald-50 md:py-4 md:text-lg md:px-10 transition-all duration-300"
              >
                Sign In
              </Link>
            </div>
          </div>
        </div>
      </div>
 
      {/* Features Section */}
      <div className="py-20 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="text-base font-semibold text-emerald-600 uppercase tracking-wide">Features</h2>
            <p className="mt-3 text-3xl md:text-4xl font-extrabold text-gray-900">
              Everything You Need to Succeed
            </p>
            <p className="mt-4 max-w-2xl text-lg text-gray-600 lg:mx-auto">
              Prodexa provides powerful features to help you manage tasks efficiently.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            <div className="bg-white p-8 rounded-2xl shadow-md hover:shadow-xl transition-shadow">
              <div className="inline-flex items-center justify-center h-14 w-14 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-500 text-white mb-6">
                <svg className="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-3">Lightning Fast</h3>
              <p className="text-gray-600">
                Experience near-instantaneous responses with our optimized platform.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-md hover:shadow-xl transition-shadow">
              <div className="inline-flex items-center justify-center h-14 w-14 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-500 text-white mb-6">
                <svg className="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-3">AI-Powered</h3>
              <p className="text-gray-600">
                Leverage AI to intelligently organize and prioritize your tasks.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-md hover:shadow-xl transition-shadow">
              <div className="inline-flex items-center justify-center h-14 w-14 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-500 text-white mb-6">
                <svg className="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-3">Secure by Design</h3>
              <p className="text-gray-600">
                Enterprise-grade security with Clerk authentication.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-md hover:shadow-xl transition-shadow">
              <div className="inline-flex items-center justify-center h-14 w-14 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-500 text-white mb-6">
                <svg className="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-3">Smart Organization</h3>
              <p className="text-gray-600">
                Organize tasks with intelligent categorization and priority levels.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-md hover:shadow-xl transition-shadow">
              <div className="inline-flex items-center justify-center h-14 w-14 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-500 text-white mb-6">
                <svg className="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-3">AI Chatbot</h3>
              <p className="text-gray-600">
                Manage tasks through natural conversation with AI.
              </p>
            </div>

            <div className="bg-white p-8 rounded-2xl shadow-md hover:shadow-xl transition-shadow">
              <div className="inline-flex items-center justify-center h-14 w-14 rounded-xl bg-gradient-to-br from-emerald-500 to-teal-500 text-white mb-6">
                <svg className="h-7 w-7" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-3">Analytics</h3>
              <p className="text-gray-600">
                Track productivity with detailed analytics and insights.
              </p>
            </div>
          </div>
        </div>
      </div>
         {/* Professional Illustration Section - Below Hero */}
      <div className="bg-white py-16">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-10">
            <h3 className="text-2xl md:text-3xl font-bold text-gray-900 mb-3">
              Manage Your Tasks Effortlessly
            </h3>
            <p className="text-base text-gray-600 max-w-2xl mx-auto">
              Stay organized and boost your productivity with our intuitive task management system
            </p>
          </div>

          <div className="relative">
            {/* Background decoration */}
            <div className="absolute inset-0 bg-gradient-to-r from-emerald-50 to-teal-50 rounded-2xl transform rotate-1 opacity-50"></div>

            {/* Main illustration card */}
            <div className="relative bg-white p-6 md:p-8 rounded-2xl shadow-xl border border-gray-100">
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-center">
                {/* Left side - Task list visualization */}
                <div className="space-y-4">
                  <div className="flex items-center space-x-3 p-3 bg-gradient-to-r from-emerald-50 to-teal-50 rounded-lg border border-emerald-100">
                    <div className="flex-shrink-0">
                      <div className="h-5 w-5 bg-emerald-500 rounded-full flex items-center justify-center">
                        <svg className="h-3 w-3 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="3" d="M5 13l4 4L19 7" />
                        </svg>
                      </div>
                    </div>
                    <div className="flex-1">
                      <div className="h-2 bg-gray-800 rounded w-3/4 mb-1"></div>
                      <div className="h-1.5 bg-gray-400 rounded w-1/2"></div>
                    </div>
                  </div>

                  <div className="flex items-center space-x-3 p-3 bg-white rounded-lg border border-gray-200 shadow-sm">
                    <div className="flex-shrink-0">
                      <div className="h-5 w-5 bg-emerald-500 rounded-full flex items-center justify-center">
                        <svg className="h-3 w-3 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="3" d="M5 13l4 4L19 7" />
                        </svg>
                      </div>
                    </div>
                    <div className="flex-1">
                      <div className="h-2 bg-gray-800 rounded w-2/3 mb-1"></div>
                      <div className="h-1.5 bg-gray-400 rounded w-1/3"></div>
                    </div>
                  </div>

                  <div className="flex items-center space-x-3 p-3 bg-white rounded-lg border border-gray-200 shadow-sm">
                    <div className="flex-shrink-0">
                      <div className="h-5 w-5 bg-amber-400 rounded-full flex items-center justify-center">
                        <span className="text-white text-xs font-bold">!</span>
                      </div>
                    </div>
                    <div className="flex-1">
                      <div className="h-2 bg-gray-800 rounded w-5/6 mb-1"></div>
                      <div className="h-1.5 bg-gray-400 rounded w-1/4"></div>
                    </div>
                  </div>

                  <div className="flex items-center space-x-3 p-3 bg-white rounded-lg border border-gray-200 shadow-sm">
                    <div className="flex-shrink-0">
                      <div className="h-5 w-5 bg-gray-300 rounded-full border-2 border-gray-400"></div>
                    </div>
                    <div className="flex-1">
                      <div className="h-2 bg-gray-800 rounded w-1/2 mb-1"></div>
                      <div className="h-1.5 bg-gray-400 rounded w-1/3"></div>
                    </div>
                  </div>
                </div>

                {/* Right side - Stats and progress */}
                <div className="space-y-8">
                  {/* Progress circle */}
                  <div className="text-center">
                    <div className="relative inline-flex items-center justify-center">
                      <svg className="h-40 w-40 transform -rotate-90">
                        <circle
                          className="text-gray-200"
                          strokeWidth="12"
                          stroke="currentColor"
                          fill="transparent"
                          r="70"
                          cx="80"
                          cy="80"
                        />
                        <circle
                          className="text-emerald-500"
                          strokeWidth="12"
                          strokeDasharray={440}
                          strokeDashoffset={440 - (440 * 85) / 100}
                          strokeLinecap="round"
                          stroke="currentColor"
                          fill="transparent"
                          r="70"
                          cx="80"
                          cy="80"
                        />
                      </svg>
                      <div className="absolute inset-0 flex items-center justify-center">
                        <span className="text-4xl font-bold text-gray-900">85%</span>
                      </div>
                    </div>
                    <p className="mt-4 text-lg font-semibold text-gray-700">Tasks Completed</p>
                  </div>

                  {/* Stats grid */}
                  <div className="grid grid-cols-2 gap-4">
                    <div className="bg-gradient-to-br from-emerald-50 to-teal-50 p-4 rounded-xl text-center">
                      <p className="text-3xl font-bold text-emerald-600">24</p>
                      <p className="text-sm text-gray-600 mt-1">Total Tasks</p>
                    </div>
                    <div className="bg-gradient-to-br from-amber-50 to-orange-50 p-4 rounded-xl text-center">
                      <p className="text-3xl font-bold text-amber-600">4</p>
                      <p className="text-sm text-gray-600 mt-1">Pending</p>
                    </div>
                  </div>

                  {/* Productivity badge */}
                  <div className="bg-gradient-to-r from-emerald-500 to-teal-500 p-4 rounded-xl text-center text-white">
                    <div className="flex items-center justify-center space-x-2">
                      <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                      </svg>
                      <span className="text-lg font-semibold">Productivity Up 35%</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
   
      {/* CTA Section */}
      <div className="bg-gradient-to-r from-emerald-700 to-teal-700">
        <div className="max-w-7xl mx-auto py-16 px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl font-extrabold text-white sm:text-4xl">
            Ready to Boost Your Productivity?
          </h2>
          <p className="mt-4 text-xl text-emerald-100 max-w-2xl mx-auto">
            Join thousands of users who trust Prodexa to manage their tasks.
          </p>
          <div className="mt-8 flex justify-center">
            <Link
              href="/signup"
              className="px-8 py-4 border border-transparent text-base font-medium rounded-xl text-emerald-700 bg-white hover:bg-emerald-50 md:py-4 md:text-lg md:px-10 transition-all shadow-lg"
            >
              Start Free Trial
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
}
