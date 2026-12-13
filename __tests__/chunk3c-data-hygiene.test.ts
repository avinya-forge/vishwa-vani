/**
 * Chunk 3c data hygiene (LIC-002, 13 Dec 2026): a refused source must not be active.
 */
import fs from 'fs'
import path from 'path'

const root = path.join(__dirname, '..')
const names = (dir: string) => (fs.existsSync(dir) ? fs.readdirSync(dir) : [])

describe('LIC-002: refused sources are not in the active data', () => {
  const refused = names(path.join(root, 'data/sources/not-allowed'))
    .filter(f => f.endsWith('.json'))
    .map(f => f.replace(/\.json$/, ''))

  it('the refused list is not empty', () => {
    expect(refused.length).toBeGreaterThan(0)
  })

  it.each(refused)('%s is not active in data/sources or data/2-silver', id => {
    expect(names(path.join(root, 'data/sources')).includes(`${id}.json`)).toBe(false)
    const silver = ['bhagavad-gita', 'isha-upanishad', 'kena-upanishad', 'yoga-sutras']
      .flatMap(b => names(path.join(root, 'data/2-silver', b, 'sourced')))
    expect(silver.includes(`${id}.jsonl`)).toBe(false)
  })
})

describe('SRC-001: the source registry is generated and every parser exists', () => {
  it('docs/sources.md matches data/sources/ (checked by the generator)', () => {
    const { execFileSync } = require('child_process') as typeof import('child_process')
    const out = execFileSync('python3', ['-I', 'scripts/pipeline/source_registry.py', '--check'], { cwd: root, encoding: 'utf8' })
    expect(out).toMatch(/matches/)
  })
  it('no record names a parser that is missing', () => {
    const md = fs.readFileSync(path.join(root, 'docs/sources.md'), 'utf8')
    expect(md.split('\n').filter(l => l.includes('| NO |'))).toEqual([])
  })
})
