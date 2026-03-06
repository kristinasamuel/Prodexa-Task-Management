// SSO Callback for Clerk authentication
// This route is used by Clerk to handle SSO authentication callbacks
// Clerk handles this automatically - this file is kept for compatibility

export async function GET() {
  // Clerk's middleware will handle the SSO callback
  // No additional handling needed here
  return new Response(null, { status: 200 });
}
