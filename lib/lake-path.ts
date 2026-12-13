import path from 'path'

/**
 * Where the server reads the lake database (SEC-017a, PERF-001).
 * The file lives in data/private/, not public/, so it is never served as a static download.
 * It is bundled into the server functions by outputFileTracingIncludes (next.config.ts).
 * VEDIC_LAKE_PATH overrides the location (tests use a temp copy).
 */
export function lakeDbPath(file: string = 'vedic-lake.db'): string {
  if (process.env.VEDIC_LAKE_PATH) return process.env.VEDIC_LAKE_PATH
  return path.join(process.cwd(), 'data', 'private', path.basename(file))
}
