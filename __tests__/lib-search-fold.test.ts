/** SEARCH-001: diacritic folding for search. */
import { foldForSearch, matchesFolded } from '@/lib/search-fold'

describe('foldForSearch (SEARCH-001)', () => {
  it('folds macrons, dots and retroflex letters to plain letters', () => {
    expect(foldForSearch('dhārma')).toBe('dharma')
    expect(foldForSearch('karmaṇy')).toBe('karmany')
    expect(foldForSearch('Yogaḥ')).toBe('yogah')
    expect(foldForSearch('śāntiḥ')).toBe('santih')
  })
  it('is case-insensitive and collapses spaces', () => {
    expect(foldForSearch('  Bhagavad   GĪTĀ ')).toBe('bhagavad gita')
  })
  it('two spellings of one word give the same key', () => {
    expect(foldForSearch('ātman')).toBe(foldForSearch('atman'))
  })
})

describe('matchesFolded', () => {
  it('finds a diacritic-free query in diacritic text', () => {
    expect(matchesFolded('karmaṇy evādhikāras te', 'karmany adhikaras')).toBe(true)
  })
  it('requires every word', () => {
    expect(matchesFolded('karmaṇy evādhikāras te', 'karmany moksha')).toBe(false)
  })
  it('an empty query matches nothing', () => {
    expect(matchesFolded('anything', '   ')).toBe(false)
  })
})
