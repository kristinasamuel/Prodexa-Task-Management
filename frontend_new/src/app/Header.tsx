'use client';

import { useState } from 'react';
import Link from 'next/link';
import { usePathname, useRouter } from 'next/navigation';
import { useUser, useClerk } from '@clerk/nextjs';

const Header = () => {
  const pathname = usePathname();
  const { user, isLoaded, isSignedIn } = useUser();
  const clerk = useClerk();
  const router = useRouter();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  const handleSignOut = async () => {
    await clerk.signOut();
    router.push('/');
    setMobileMenuOpen(false);
  };

  // Show minimal header while Clerk loads
  if (!isLoaded) {
    return (
      <header className="bg-gradient-to-r from-white to-gray-50 shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <Link href="/" className="flex-shrink-0 flex items-center">
                <h1 className="text-xl font-bold bg-gradient-to-r from-emerald-600 to-teal-600 bg-clip-text text-transparent uppercase ">Prodexa</h1>
              </Link>
            </div>
          </div>
        </div>
      </header>
    );
  }

  return (
    <header className="bg-gradient-to-r from-white via-emerald-50 to-teal-50 shadow-md sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <Link
              href="/"
              className="flex-shrink-0 flex items-center"
              onClick={() => mobileMenuOpen && setMobileMenuOpen(false)}
            >
              <h1 className="text-xl font-bold bg-gradient-to-r from-emerald-600 to-teal-600 bg-clip-text text-transparent uppercase">Prodexa</h1>
            </Link>

            {/* Desktop Navigation */}
            <nav className="hidden md:flex space-x-4 ml-6">
              <Link
                href="/"
                className={`px-3 py-2 rounded-md text-sm font-medium ${
                  pathname === '/'
                    ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                    : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                } transition-colors duration-200`}
              >
                Home
              </Link>
              {isSignedIn && (
                <>
                  <Link
                    href="/dashboard"
                    className={`px-3 py-2 rounded-md text-sm font-medium ${
                      pathname === '/dashboard'
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    } transition-colors duration-200`}
                  >
                    Dashboard
                  </Link>
                  <Link
                    href="/tasks"
                    className={`px-3 py-2 rounded-md text-sm font-medium ${
                      pathname === '/tasks'
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    } transition-colors duration-200`}
                  >
                    Tasks
                  </Link>
                  <Link
                    href="/ai-chatbot"
                    className={`px-3 py-2 rounded-md text-sm font-medium ${
                      pathname === '/ai-chatbot'
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    } transition-colors duration-200`}
                  >
                    AI Chatbot
                  </Link>
                </>
              )}
            </nav>
          </div>

          <div className="flex items-center md:hidden">
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              className="inline-flex items-center justify-center p-2 rounded-md text-gray-700 hover:text-gray-900 hover:bg-gradient-to-r hover:from-blue-50 hover:to-indigo-50 focus:outline-none focus:ring-2 focus:ring-inset focus:ring-blue-500"
              aria-expanded="false"
            >
              <span className="sr-only">Open main menu</span>
              <svg className={`${mobileMenuOpen ? 'hidden' : 'block'} h-6 w-6`} xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M4 6h16M4 12h16M4 18h16" />
              </svg>
              <svg className={`${mobileMenuOpen ? 'block' : 'hidden'} h-6 w-6`} xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M6 18L18 6M6 6l12 12" />
              </svg>
            </button>
          </div>

          {/* Desktop User Actions */}
          <div className="hidden md:flex items-center">
            {isSignedIn ? (
              <div className="flex items-center space-x-4">
                <span className="text-sm text-gray-700">
                  {user?.firstName || user?.emailAddresses[0]?.emailAddress}
                </span>
                <button
                  onClick={handleSignOut}
                  className="ml-4 px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-gradient-to-r from-red-600 to-red-700 hover:from-red-700 hover:to-red-800 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 transition-colors duration-200 shadow-sm"
                >
                  Logout
                </button>
              </div>
            ) : (
              <div className="flex space-x-4">
                <Link
                  href="/login"
                  className={`px-3 py-2 rounded-md text-sm font-medium ${
                    pathname.startsWith('/login')
                      ? 'bg-gradient-to-r from-blue-100 to-indigo-100 text-blue-700'
                      : 'text-gray-700 hover:bg-gradient-to-r hover:from-blue-50 hover:to-indigo-50 hover:text-gray-900'
                  } transition-colors duration-200`}
                >
                  Login
                </Link>
                <Link
                  href="/signup"
                  className={`px-3 py-2 rounded-md text-sm font-medium ${
                    pathname.startsWith('/signup')
                      ? 'bg-gradient-to-r from-blue-100 to-indigo-100 text-blue-700'
                      : 'text-gray-700 hover:bg-gradient-to-r hover:from-blue-50 hover:to-indigo-50 hover:text-gray-900'
                  } transition-colors duration-200`}
                >
                  Sign Up
                </Link>
              </div>
            )}
          </div>
        </div>

        {/* Mobile menu */}
        {mobileMenuOpen && (
          <div className="md:hidden">
            <div className="pt-2 pb-3 space-y-1">
              <Link
                href="/"
                className={`block px-3 py-2 rounded-md text-base font-medium ${
                  pathname === '/'
                    ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                    : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                }`}
                onClick={() => setMobileMenuOpen(false)}
              >
                Home
              </Link>
              {isSignedIn && (
                <>
                  <Link
                    href="/dashboard"
                    className={`block px-3 py-2 rounded-md text-base font-medium ${
                      pathname === '/dashboard'
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    }`}
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    Dashboard
                  </Link>
                  <Link
                    href="/tasks"
                    className={`block px-3 py-2 rounded-md text-base font-medium ${
                      pathname === '/tasks'
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    }`}
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    Tasks
                  </Link>
                  <Link
                    href="/ai-chatbot"
                    className={`block px-3 py-2 rounded-md text-base font-medium ${
                      pathname === '/ai-chatbot'
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    }`}
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    AI Chatbot
                  </Link>
                </>
              )}
              {!isSignedIn && (
                <>
                  <Link
                    href="/login"
                    className={`block px-3 py-2 rounded-md text-base font-medium ${
                      pathname.startsWith('/login')
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    }`}
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    Login
                  </Link>
                  <Link
                    href="/signup"
                    className={`block px-3 py-2 rounded-md text-base font-medium ${
                      pathname.startsWith('/signup')
                        ? 'bg-gradient-to-r from-emerald-100 to-teal-100 text-emerald-700'
                        : 'text-gray-700 hover:bg-gradient-to-r hover:from-emerald-50 hover:to-teal-50 hover:text-gray-900'
                    }`}
                    onClick={() => setMobileMenuOpen(false)}
                  >
                    Sign Up
                  </Link>
                </>
              )}
              {isSignedIn && (
                <div className="pt-4 pb-3 border-t border-gray-200">
                  <div className="px-3 flex items-center justify-between">
                    <span className="text-sm text-gray-700">
                      {user?.firstName || user?.emailAddresses[0]?.emailAddress}
                    </span>
                    <button
                      onClick={handleSignOut}
                      className="px-3 py-1 border border-transparent text-xs font-medium rounded-md text-white bg-gradient-to-r from-red-600 to-red-700 hover:from-red-700 hover:to-red-800"
                    >
                      Logout
                    </button>
                  </div>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </header>
  );
};

export default Header;
