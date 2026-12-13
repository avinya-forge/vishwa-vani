import type { Client } from '@libsql/client';
import { createClient } from '@libsql/client';
import path from 'path'
import { lakeDbPath } from './lake-path';
import crypto from 'crypto';
import fs from 'fs';
import type { NVFFragment } from './nvf';
import { migrateToNVF } from './nvf';

const isProd = process.env.NODE_ENV === 'production';
const keySource = process.env.LAKE_KEY || process.env.LAKE_SECRET_KEY || '';

// Fail closed without breaking `next build`: decrypt() refuses to return content in production
// without a key; the missing key is reported loudly on first database use instead of at import time.
let missingKeyReported = false;
function reportMissingKey(): void {
  if (isProd && !keySource && !missingKeyReported) {
    missingKeyReported = true;
    console.error('[ServerLake] Missing LAKE_KEY or LAKE_SECRET_KEY in production: encrypted content will not be served.');
  }
}

const devKeySource = keySource || crypto.randomBytes(32).toString('hex');
const SECRET_KEY = crypto.createHash('sha256').update(devKeySource).digest();

function decrypt(encryptedText: string): string {
  if (encryptedText.startsWith('{')) return encryptedText; // Already plain text
  if (!keySource) {
    if (isProd) throw new Error('Decryption disabled in production: missing LAKE_KEY');
    return encryptedText; // Fallback to raw encrypted text in dev if no key
  }

  try {
    const [ivHex, authTagHex, encryptedData] = encryptedText.split(':');
    const iv = Buffer.from(ivHex, 'hex');
    const authTag = Buffer.from(authTagHex, 'hex');
    const decipher = crypto.createDecipheriv('aes-256-gcm', SECRET_KEY, iv);
    decipher.setAuthTag(authTag);
    let decrypted = decipher.update(encryptedData, 'hex', 'utf8');
    decrypted += decipher.final('utf8');
    return decrypted;
  } catch (e) {
    if (isProd) throw new Error('SERVER LAKE: Decrypt failed. Failing closed.');
    console.warn('SERVER LAKE: Decrypt failed. Returning raw value.', e);
    return encryptedText;
  }
}

/**
 * Vishwa-Vani: Server-Side Lake Engine (Normalized) 🌊
 * 
 * Extracts data from Turso Edge / LibSQL store and normalizes it into 
 * Normalized Vedic Fragment (NVF) format for the UI.
 */

let cachedClient: Client | null = null;

function getClient(lakeFile: string): Client {
  reportMissingKey();
  if (cachedClient) return cachedClient;

  // DB-001: Connect to Turso if environment variables are provided
  if (process.env.TURSO_DATABASE_URL) {
    console.log('[ServerLake] Connecting to Remote Turso Edge Database...');
    cachedClient = createClient({
      url: process.env.TURSO_DATABASE_URL,
      authToken: process.env.TURSO_AUTH_TOKEN,
    });
    return cachedClient;
  }

  // Fallback to local SQLite file for local dev / unmigrated states
  // SEC-017a: the database is read from data/private/ (see lib/lake-path.ts), never from public/.
  let dbPath = lakeDbPath(lakeFile);

  if (!fs.existsSync(/*turbopackIgnore: true*/ dbPath)) {
    const fallbacks = [
      path.join(process.cwd(), '..', 'data', 'private', path.basename(lakeFile)),
      path.join(process.cwd(), '..', '..', 'data', 'private', path.basename(lakeFile)),
      path.join('/vercel/path0/data/private', path.basename(lakeFile))
    ];
    for (const fb of fallbacks) {
      if (fs.existsSync(/*turbopackIgnore: true*/ fb)) {
        dbPath = fb;
        break;
      }
    }
  }

  if (!fs.existsSync(/*turbopackIgnore: true*/ dbPath)) {
    console.error('[ServerLake] FATAL: vedic-lake.db NOT FOUND in data/private/ and TURSO_DATABASE_URL is missing and TURSO_DATABASE_URL is missing.');
    throw new Error('SQLITE_CANTOPEN: DB missing and no Turso URL provided.');
  }

  console.log(`[ServerLake] Connecting to Local LibSQL file: ` + dbPath);
  cachedClient = createClient({
    url: `file:` + dbPath
  });
  
  return cachedClient;
}

export async function getVersesFromLakeServer(textSlug: string, chapter: number, lakeFile: string = 'vedic-lake.db'): Promise<NVFFragment[]> {
  try {
    const client = getClient(lakeFile);
    
    // LibSQL uses async execute
    const query = `SELECT content FROM verses WHERE text_slug = ? AND chapter = ? ORDER BY verse ASC`;
    const result = await client.execute({
      sql: query,
      args: [textSlug, chapter]
    });

    const fragments = result.rows.map((row) => {
      try {
        const decrypted = decrypt(row.content as string);
        const raw = JSON.parse(decrypted);
        return migrateToNVF(raw, textSlug, chapter);
      } catch (e) {
        console.error(`SERVER LAKE: JSON parse fail`, e);
        return null;
      }
    }).filter(f => f !== null) as NVFFragment[];
    
    return fragments;
  } catch (err) {
    console.error('SERVER LAKE: Connection or Query error', err);
    throw err;
  }
}

export async function getDynamicDatabaseVersesCount(lakeFile: string = 'vedic-lake.db'): Promise<number> {
  try {
    const client = getClient(lakeFile);
    const query = `SELECT count(*) as count FROM verses`;
    const result = await client.execute(query);
    if (result.rows.length > 0) {
      return Number(result.rows[0].count) || 0;
    }
    return 0;
  } catch (err) {
    console.error('SERVER LAKE: Connection or Query error while fetching count', err);
    return 0;
  }
}

export async function getKnowledgeTokensFromLakeServer(lakeFile: string = 'vedic-lake.db') {
  try {
    const client = getClient(lakeFile);
    const result = await client.execute('SELECT * FROM knowledge_tokens ORDER BY domain ASC, chapter ASC');
    return result.rows.map(row => ({
      id: row.id as string,
      domain: row.domain as string,
      domainLabel: row.domain_label as string,
      title: row.title as string,
      sanskritTerm: row.sanskrit_term as string,
      scriptureSlug: row.scripture_slug as string,
      scriptureName: row.scripture_name as string,
      chapter: Number(row.chapter),
      verseRange: row.verse_range as string,
      ancientObservation: row.ancient_observation as string,
      modernCorroboration: row.modern_corroboration as string,
      empiricalFact: row.empirical_fact as string,
      keyCitations: typeof row.key_citations === 'string' ? JSON.parse(row.key_citations) : row.key_citations,
      tags: typeof row.tags === 'string' ? JSON.parse(row.tags) : row.tags,
    }));
  } catch (err) {
    console.warn('SERVER LAKE: Failed to fetch knowledge tokens from DB, fallback available', err);
    return [];
  }
}


import { COMPLETED_BOOK_STATS, PIPELINE_BOOK_STATS, COMPLETED_BOOKS_SLUGS, getAvailableTexts } from './texts';
import { getLiveScholars } from './scholars';

export async function getDynamicLibraryStats() {
  const dbCount = await getDynamicDatabaseVersesCount().catch(() => 0);

  const completedVerses = Object.values(COMPLETED_BOOK_STATS).reduce((acc, b) => acc + b.verses, 0);
  const completedChapters = Object.values(COMPLETED_BOOK_STATS).reduce((acc, b) => acc + b.chapters, 0);
  const completedBooks = COMPLETED_BOOKS_SLUGS.length;

  const pipelineEntries = Object.entries(PIPELINE_BOOK_STATS);
  const silverEntries = pipelineEntries.filter(([, b]) => b.tier === 'silver');
  const bronzeEntries = pipelineEntries.filter(([, b]) => b.tier === 'bronze');

  const silverBooks = silverEntries.length;
  const silverChapters = silverEntries.reduce((acc, [, b]) => acc + b.chapters, 0);
  const silverVerses = silverEntries.reduce((acc, [, b]) => acc + b.verses, 0);

  const bronzeBooks = bronzeEntries.length;
  const bronzeChapters = bronzeEntries.reduce((acc, [, b]) => acc + b.chapters, 0);
  const bronzeVerses = bronzeEntries.reduce((acc, [, b]) => acc + b.verses, 0);

  const pipelineBooks = pipelineEntries.length;
  const pipelineVerses = silverVerses + bronzeVerses;
  const pipelineChapters = silverChapters + bronzeChapters;

  const available = getAvailableTexts();

  const databaseVerses = dbCount > 0 ? dbCount : 126306;

  return {
    completedBooks,
    completedChapters,
    completedVerses,
    silverBooks,
    silverChapters,
    silverVerses,
    bronzeBooks,
    bronzeChapters,
    bronzeVerses,
    pipelineBooks,
    pipelineChapters,
    pipelineVerses,
    databaseVerses,
    totalBooks: available.length,
    totalChapters: available.reduce((acc, t) => acc + t.totalChapters, 0),
    totalVerses: `${(completedVerses + pipelineVerses).toLocaleString()}+`,
    targetVerses: '100,000+',
    totalAuthors: getLiveScholars().length,
    totalLangs: 4,
    categories: Array.from(new Set(available.map(t => t.category)))
  };
}

export interface SubscriberRecord {
  id?: string;
  email: string;
  language?: string;
  visitorId?: string;
  scripturePreference?: string;
  status?: string;
  createdAt?: string;
}

const inMemorySubscribers = new Map<string, SubscriberRecord>();

export async function addSubscriber(
  sub: SubscriberRecord,
  lakeFile: string = 'vedic-lake.db'
): Promise<{ success: boolean; isNew: boolean; message: string }> {
  const email = sub.email.toLowerCase().trim();
  const language = sub.language || 'en';
  const visitorId = sub.visitorId || null;
  const preference = sub.scripturePreference || 'all';
  const now = new Date().toISOString();
  const subId = sub.id || `sub_${Date.now()}_${Math.random().toString(36).substring(2, 9)}`;

  const record: SubscriberRecord = {
    id: subId,
    email,
    language,
    visitorId: visitorId || undefined,
    scripturePreference: preference,
    status: 'active',
    createdAt: now,
  };

  try {
    const client = getClient(lakeFile);

    // Ensure subscribers table exists
    await client.execute(`
      CREATE TABLE IF NOT EXISTS subscribers (
        id TEXT PRIMARY KEY,
        email TEXT UNIQUE NOT NULL,
        language TEXT DEFAULT 'en',
        visitor_id TEXT,
        scripture_preference TEXT DEFAULT 'all',
        status TEXT DEFAULT 'active',
        created_at TEXT NOT NULL
      )
    `);

    await client.execute(`
      CREATE INDEX IF NOT EXISTS idx_subscribers_email ON subscribers(email)
    `);

    // Check if email already exists
    const existing = await client.execute({
      sql: 'SELECT id, email, status FROM subscribers WHERE email = ?',
      args: [email]
    });

    if (existing.rows.length > 0) {
      await client.execute({
        sql: `UPDATE subscribers 
              SET language = ?, 
                  visitor_id = COALESCE(?, visitor_id), 
                  scripture_preference = ?, 
                  status = 'active'
              WHERE email = ?`,
        args: [language, visitorId, preference, email]
      });
      inMemorySubscribers.set(email, record);
      return { success: true, isNew: false, message: 'Preferences updated successfully.' };
    }

    // Insert new subscriber
    await client.execute({
      sql: `INSERT INTO subscribers (id, email, language, visitor_id, scripture_preference, status, created_at)
            VALUES (?, ?, ?, ?, ?, 'active', ?)`,
      args: [subId, email, language, visitorId, preference, now]
    });

    inMemorySubscribers.set(email, record);
    return { success: true, isNew: true, message: 'Subscribed successfully.' };
  } catch (err: unknown) {
    const errMsg = err instanceof Error ? err.message : String(err);
    console.warn('SERVER LAKE: LibSQL write fallback triggered for subscriber:', errMsg);

    // BUG-089: a write that did not reach the database is not a subscription. Reporting success
    // here told visitors they were subscribed while the signup was lost on the next cold start.
    return {
      success: false,
      isNew: false,
      message: 'Signups are temporarily unavailable. Please try again later.',
    };
  }
}

export async function getAllSubscribers(lakeFile: string = 'vedic-lake.db'): Promise<SubscriberRecord[]> {
  const subscribersMap = new Map<string, SubscriberRecord>();

  // Add in-memory entries first
  for (const [email, sub] of inMemorySubscribers.entries()) {
    subscribersMap.set(email, sub);
  }

  try {
    const client = getClient(lakeFile);
    await client.execute(`
      CREATE TABLE IF NOT EXISTS subscribers (
        id TEXT PRIMARY KEY,
        email TEXT UNIQUE NOT NULL,
        language TEXT DEFAULT 'en',
        visitor_id TEXT,
        scripture_preference TEXT DEFAULT 'all',
        status TEXT DEFAULT 'active',
        created_at TEXT NOT NULL
      )
    `);

    const res = await client.execute("SELECT * FROM subscribers ORDER BY created_at DESC");
    for (const row of res.rows) {
      const email = String(row.email).toLowerCase();
      subscribersMap.set(email, {
        id: String(row.id),
        email,
        language: String(row.language || 'en'),
        visitorId: row.visitor_id ? String(row.visitor_id) : undefined,
        scripturePreference: String(row.scripture_preference || 'all'),
        status: String(row.status || 'active'),
        createdAt: String(row.created_at || ''),
      });
    }
  } catch (err) {
    console.warn('SERVER LAKE: Failed to read subscribers from database, returning in-memory:', err);
  }

  return Array.from(subscribersMap.values());
}

export async function getSubscribersCount(lakeFile: string = 'vedic-lake.db'): Promise<number> {
  try {
    const all = await getAllSubscribers(lakeFile);
    return all.filter(s => s.status === 'active').length;
  } catch (err) {
    console.error('SERVER LAKE: Error fetching subscriber count', err);
    return inMemorySubscribers.size;
  }
}

