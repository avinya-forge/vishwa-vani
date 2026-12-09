import { notFound } from 'next/navigation';
import type { ReactNode } from 'react';

// The engine console is an operator tool. In production it is hidden unless
// ENABLE_ADMIN_CONSOLE is 'true'; its API calls also need ADMIN_API_TOKEN
// (see lib/admin-guard.ts).
export const dynamic = 'force-dynamic';

export default function AdminLayout({ children }: { children: ReactNode }) {
  if (process.env.NODE_ENV === 'production' && process.env.ENABLE_ADMIN_CONSOLE !== 'true') {
    notFound();
  }
  return <>{children}</>;
}
