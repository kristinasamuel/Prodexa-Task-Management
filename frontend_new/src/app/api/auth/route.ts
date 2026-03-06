import { clerkClient } from '@clerk/nextjs/server';

export async function GET() {
  return Response.json({ status: 'ok' });
}
