import { notFound } from 'next/navigation';
import type { ReactNode } from 'react';

// The engine status page is an operator view. In production it is hidden unless
// ENABLE_ENGINE_PAGE is 'true' (similar to the admin console, see app/admin/layout.tsx).
export const dynamic = 'force-dynamic';

export default function EngineLayout({ children }: { children: ReactNode }) {
  if (process.env.NODE_ENV === 'production' && process.env.ENABLE_ENGINE_PAGE !== 'true') {
    notFound();
  }
  return <>{children}</>;
}
