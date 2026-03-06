'use client';

import { SignUp } from '@clerk/nextjs';

export default function SignupPage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-50 via-blue-50 to-indigo-50 py-12 px-4 sm:px-6 lg:px-8">
      <SignUp
        appearance={{
          elements: {
            rootBox: 'w-full max-w-md mx-auto',
            card: 'bg-white shadow-2xl rounded-2xl',
            headerTitle: 'text-2xl sm:text-3xl font-bold text-gray-900 text-center',
            headerSubtitle: 'text-gray-600 text-center text-sm',
            socialButtonsBlockButton:
              'border-gray-300 hover:bg-gray-50 text-gray-700 py-2.5',
            socialButtonsBlockButtonText: 'text-sm font-medium',
            dividerLine: 'bg-gray-200',
            dividerText: 'text-gray-500 text-xs',
            formFieldLabel: 'text-gray-700 font-medium text-sm',
            formFieldInput:
              'border-gray-300 focus:border-blue-500 focus:ring-blue-500 rounded-lg text-sm',
            formButtonPrimary:
              'bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-medium py-2.5 rounded-lg',
            footerActionLink: 'text-blue-600 hover:text-blue-700 font-medium',
            identityPreviewEditButton: 'text-blue-600 hover:text-blue-700',
            formFieldAction: 'text-blue-600 hover:text-blue-700 text-sm',
          },
          layout: {
            socialButtonsPlacement: 'top',
            socialButtonsVariant: 'blockButton',
          },
        }}
        routing="path"
        path="/signup"
        signInUrl="/login"
        afterSignUpUrl="/dashboard"
      />
    </div>
  );
}
