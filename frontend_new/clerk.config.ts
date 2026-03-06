// Clerk Configuration
// This config is used for ClerkProvider appearance and routing settings

export const clerkConfig = {
  appearance: {
    elements: {
      formButtonPrimary: 'bg-emerald-600 hover:bg-emerald-700',
    },
  },
  signInUrl: '/login',
  signUpUrl: '/signup',
  afterSignInUrl: '/dashboard',
  afterSignUpUrl: '/dashboard',
};

export default clerkConfig;
