/**
 * Vedic Labs Registry (APP-702)
 *
 * Maps each educational micro-app to the book, chapter, and verse context
 * where it is most relevant. Used by the reading interface to surface
 * contextual app suggestions without hard-coding them in component logic.
 */

export interface LabAppEntry {
  /** Unique identifier matching the component file name */
  id: string
  /** Display name shown to the reader */
  name: string
  /** Short description of what the app does */
  description: string
  /** Route to the lab in the /lab studio (`/lab?tool=<id>`) */
  path: string
  /** Books where this app is relevant (slug array; empty = all books) */
  books: string[]
  /** Chapter numbers where this app is especially relevant (empty = all chapters) */
  chapters?: number[]
  /** Key philosophical topic tags for semantic matching */
  topics: string[]
  /** Whether the app is ready for users (false = prototype/coming soon) */
  available: boolean
  /** True if the app is a PoC / placeholder algorithm */
  isPrototype?: boolean
}

export const VEDIC_LABS_REGISTRY: LabAppEntry[] = [
  {
    id: 'karma-yoga-simulator',
    name: 'Karma Yoga Simulator',
    description: 'Practice detached action through interactive scenarios drawn from Gita Chapter 3.',
    path: '/lab?tool=karma-yoga-simulator',
    books: ['bhagavad-gita'],
    chapters: [3],
    topics: ['karma', 'action', 'detachment', 'duty'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'moksha-path-navigator',
    name: 'Moksha Path Navigator',
    description: 'Interactive journey through liberation paths from Gita Chapters 8, 12, and 13.',
    path: '/lab?tool=moksha-path-navigator',
    books: ['bhagavad-gita'],
    chapters: [8, 12, 13],
    topics: ['moksha', 'liberation', 'yoga', 'devotion'],
    available: true,
  },
  {
    id: 'chhanda-analyzer',
    name: 'Meter Analyzer',
    description: 'Detect Sanskrit verse meter (Anushtubh, Gayatri, Trishtubh) from Devanagari input.',
    path: '/lab?tool=chhanda-analyzer',
    books: [],
    topics: ['metre', 'chhanda', 'prosody', 'Sanskrit'],
    available: true,
    isPrototype: true,
  },
  {
    id: 'grammar-tokenizer',
    name: 'Sanskrit Tokenizer',
    description: 'Tokenize Sanskrit words and identify parts of speech using Paninian grammar.',
    path: '/lab?tool=grammar-tokenizer',
    books: [],
    topics: ['grammar', 'Sanskrit', 'morphology', 'Panini'],
    available: true,
    isPrototype: true,
  },
  {
    id: 'pranayama-timer',
    name: 'Pranayama Timer',
    description: 'Guided breathing sessions inspired by Yoga teachings from Gita Chapter 6.',
    path: '/lab?tool=pranayama-timer',
    books: ['bhagavad-gita'],
    chapters: [6],
    topics: ['yoga', 'meditation', 'breathing', 'dhyana'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'akshauhini-calc',
    name: 'Akshauhini Calculator',
    description: 'Visualise ancient army compositions from the Mahabharata with historical context.',
    path: '/lab?tool=akshauhini-calc',
    books: ['mahabharata'],
    topics: ['battle', 'military', 'history', 'Mahabharata'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'astro-explorer',
    name: 'Vedic Astro Explorer',
    description: 'Explore Vedic numerology and astrology concepts referenced in scripture.',
    path: '/lab?tool=astro-explorer',
    books: ['bhagavad-gita', 'mahabharata'],
    topics: ['astrology', 'numerology', 'Jyotisha'],
    available: true,
    isPrototype: true,
  },
  {
    id: 'vedic-instruments',
    name: 'Vedic Instruments',
    description: 'Listen to traditional Vedic instruments mentioned in the Mahabharata.',
    path: '/lab?tool=vedic-instruments',
    books: ['mahabharata'],
    topics: ['music', 'instruments', 'sound', 'conch'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'jnana-yoga-explorer',
    name: 'Jnana Yoga Explorer',
    description: 'Self-inquiry framework with discrimination exercises from Gita Chapter 13.',
    path: '/lab?tool=jnana-yoga-explorer',
    books: ['bhagavad-gita'],
    chapters: [13],
    topics: ['jnana', 'knowledge', 'self-inquiry', 'discrimination'],
    available: true,
  },
  {
    id: 'bhakti-yoga-compass',
    name: 'Bhakti Yoga Compass',
    description: 'Devotional practice scenarios testing surrender and equanimity from Gita Chapter 12.',
    path: '/lab?tool=bhakti-yoga-compass',
    books: ['bhagavad-gita'],
    chapters: [12],
    topics: ['bhakti', 'devotion', 'surrender', 'equanimity'],
    available: true,
  },
  {
    id: 'dharma-decision-matrix',
    name: 'Dharma Decision Matrix',
    description: 'Ethical decision-making framework derived from Gita Chapters 2 and 16.',
    path: '/lab?tool=dharma-decision-matrix',
    books: ['bhagavad-gita'],
    chapters: [2, 16],
    topics: ['dharma', 'ethics', 'decision', 'duty'],
    available: true,
  },
  {
    id: 'time-consciousness-wheel',
    name: 'Time Consciousness Wheel',
    description: 'Explore Vedic time cycles from Nimesha to Brahma\'s lifespan and discover the eternal Self beyond time.',
    path: '/lab?tool=time-consciousness-wheel',
    books: ['bhagavad-gita'],
    chapters: [8, 10],
    topics: ['time', 'cosmology', 'Brahma', 'eternity', 'Gita'],
    available: true,
  },
  {
    id: 'divine-qualities-assessment',
    name: 'Divine Qualities Assessment',
    description: 'Self-evaluate the 16 daivi and asuri qualities from Gita Chapter 16 to understand your current disposition.',
    path: '/lab?tool=divine-qualities-assessment',
    books: ['bhagavad-gita'],
    chapters: [16],
    topics: ['dharma', 'daivi', 'asuri', 'qualities', 'self-assessment'],
    available: true,
  },
  {
    id: 'meditation-state-tracker',
    name: 'Meditation State Tracker',
    description: 'Log your daily meditation state (Kshipta to Nirodha) and receive guidance from Gita Chapter 6.',
    path: '/lab?tool=meditation-state-tracker',
    books: ['bhagavad-gita'],
    chapters: [6],
    topics: ['meditation', 'dhyana', 'yoga', 'mind', 'practice'],
    available: true,
  },
  {
    id: 'isha-contemplation-guide',
    name: 'Isha Contemplation Guide',
    description: 'Guided verse-by-verse contemplation of all 18 Isha Upanishad mantras with thematic prompts for daily practice.',
    path: '/lab?tool=isha-contemplation-guide',
    books: ['isha-upanishad'],
    chapters: [1],
    topics: ['upanishad', 'meditation', 'atman', 'brahman', 'contemplation', 'isha'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'arjunas-crisis-counselor',
    name: "Arjuna's Crisis Counselor",
    description: "Play Krishna responding to Arjuna's 5 crises of doubt in Chapter 1. Choose Warrior Ethics, Knowledge, or Devotion — each path reveals a Gita teaching.",
    path: '/lab?tool=arjunas-crisis-counselor',
    books: ['bhagavad-gita'],
    chapters: [1],
    topics: ['dharma', 'arjuna', 'krishna', 'crisis', 'warrior', 'bhakti', 'jnana', 'chapter-1'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'guna-balancing-simulator',
    name: 'Guna Balancing Simulator',
    description: 'Assess your Sattva / Rajas / Tamas balance through 6 lifestyle questions. Reveals your dominant Guna, Gita teaching from Ch 14, and personalised practice guidance.',
    path: '/lab?tool=guna-balancing-simulator',
    books: ['bhagavad-gita'],
    chapters: [14],
    topics: ['guna', 'sattva', 'rajas', 'tamas', 'lifestyle', 'self-assessment', 'chapter-14'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'moksha-pathways-engine',
    name: 'Moksha Pathways Engine',
    description: 'Discover which of the 4 liberation paths suits you — Karma, Bhakti, Jnana, or Dhyana Yoga. 5 questions, personalised BG 18.66 interpretation, practice, and lineage.',
    path: '/lab?tool=moksha-pathways-engine',
    books: ['bhagavad-gita'],
    chapters: [18],
    topics: ['moksha', 'liberation', 'karma-yoga', 'bhakti', 'jnana', 'dhyana', 'chapter-18', '18.66'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'sanyasa-paradox-resolver',
    name: 'Sanyāsa Paradox Resolver',
    description: 'Resolve the Chapters 4–5 paradox: "renounce all" vs "keep acting." 5 real-life dilemmas show how both Sannyasa and Karma Yoga converge on the same Gita truth.',
    path: '/lab?tool=sanyasa-paradox-resolver',
    books: ['bhagavad-gita'],
    chapters: [4, 5],
    topics: ['sannyasa', 'karma-yoga', 'renunciation', 'action', 'svadharma', 'paradox', 'chapter-4', 'chapter-5'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'visvarupa-contemplation',
    name: 'Viśvarūpa Contemplation',
    description: 'Journey through 8 stages of Arjuna\'s vision of the Universal Form. Each stage offers a contemplation practice drawn from Chapter 11 verses.',
    path: '/lab?tool=visvarupa-contemplation',
    books: ['bhagavad-gita'],
    chapters: [11],
    topics: ['vishvarupa', 'universal-form', 'contemplation', 'meditation', 'cosmic', 'time', 'chapter-11'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'royal-science-decoder',
    name: 'Royal Science Decoder',
    description: 'Unlock the 9 secrets Krishna reveals in Chapter 9 — the Rāja Vidyā. Progressive reveal mechanic: each secret unlocks a daily practice from the King of Knowledge.',
    path: '/lab?tool=royal-science-decoder',
    books: ['bhagavad-gita'],
    chapters: [9],
    topics: ['raja-vidya', 'royal-science', 'secrets', 'devotion', 'practice', 'chapter-9'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'jnana-progression-path',
    name: 'Jñāna Progression Path',
    description: 'Map your current stage of spiritual knowing across 7 levels — from sense-bound perception to identity with Brahman. Based on Chapter 7\'s framework of jijñāsā and anubhava.',
    path: '/lab?tool=jnana-progression-path',
    books: ['bhagavad-gita'],
    chapters: [7],
    topics: ['jnana', 'knowledge', 'stages', 'self-inquiry', 'brahman', 'anubhava', 'chapter-7'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'purushottama-self-inquiry',
    name: 'Puruṣottama Self-Inquiry',
    description: 'Discover which of the three levels you currently identify with — Kshara (perishable), Akshara (imperishable), or Purushottama (Supreme). 4-question self-assessment from Chapter 15.',
    path: '/lab?tool=purushottama-self-inquiry',
    books: ['bhagavad-gita'],
    chapters: [15],
    topics: ['purushottama', 'kshara', 'akshara', 'self-inquiry', 'consciousness', 'chapter-15'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'dharmic-conflict-resolver',
    name: 'Dharmic Conflict Resolver',
    description: 'Map 6 modern dilemmas — career vs. calling, honesty vs. compassion, justice vs. peace — to the Gita\'s ethical framework. Each conflict gets Dharmic analysis, Krishna\'s principle, and a resolution path.',
    path: '/lab?tool=dharmic-conflict-resolver',
    books: ['bhagavad-gita'],
    chapters: [2, 4, 16, 18],
    topics: ['dharma', 'conflict', 'ethics', 'modern', 'svadharma', 'ahimsa', 'chapter-2', 'chapter-16', 'chapter-18'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'consciousness-state-mapper',
    name: 'Consciousness State Mapper',
    description: 'Journey through the four states — Jāgrat, Svapna, Suṣupti, Turīya — with Gītā anchors from Ch 7/13/15 and Māṇḍūkya Upaniṣad cross-references. Includes a daily state tracker.',
    path: '/lab?tool=consciousness-state-mapper',
    books: ['bhagavad-gita'],
    chapters: [7, 13, 15],
    topics: ['turiya', 'jagrat', 'svapna', 'sushupti', 'consciousness', 'mandukya', 'witness', 'atman', 'chapter-7', 'chapter-13', 'chapter-15'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'marathi-heritage-explorer',
    name: 'Marathi Heritage Explorer',
    description: 'Three-layer Bhagavad Gītā reader: Sanskrit śloka → 13th-century Sant Dnyāneshwar ovī → modern Marathi/English. Toggle layers to see vernacularisation in motion across 6 key verses.',
    path: '/lab?tool=marathi-heritage-explorer',
    books: ['bhagavad-gita'],
    chapters: [2, 3, 9, 12, 15, 18],
    topics: ['marathi', 'dnyaneshwari', 'warkari', 'heritage', 'vernacular', 'bhakti', 'all-chapters'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'commentary-comparison-tool',
    name: 'Commentary Comparison Tool',
    description: 'Side-by-side reading of 7 key Gītā verses through ISKCON (Prabhupāda) and Sant Dnyāneshwar — filter by 5 philosophical axes to see where the schools converge and diverge.',
    path: '/lab?tool=commentary-comparison-tool',
    books: ['bhagavad-gita'],
    chapters: [2, 4, 7, 9, 12, 15, 18],
    topics: ['commentary', 'comparison', 'iskcon', 'dnyaneshwar', 'lineage', 'bhakti', 'jnana', 'advaita', 'all-chapters'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'verse-guna-analyzer',
    name: 'Verse Guṇa Analyzer',
    description: 'Analyze how Krishna\'s language reflects Sattva, Rajas, and Tamas across Chapters 14–17. See verse-level Guna tagging and the overall chapter arc for each of the four Guna chapters.',
    path: '/lab?tool=verse-guna-analyzer',
    books: ['bhagavad-gita'],
    chapters: [14, 15, 16, 17],
    topics: ['guna', 'sattva', 'rajas', 'tamas', 'analysis', 'chapter-14', 'chapter-15', 'chapter-16', 'chapter-17'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'kena-sensory-inquiry',
    name: 'Kena Sensory Inquiry',
    description: "Investigate the source of mental and sensory faculties through the Kena Upanishad's method of inquiry (The Eye of the Eye).",
    path: '/lab?tool=kena-sensory-inquiry',
    books: ['kena-upanishad'],
    chapters: [1],
    topics: ['upanishad', 'brahman', 'senses', 'consciousness', 'inquiry', 'kena'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'yoga-mind-control',
    name: 'Yoga Mind Control Explorer',
    description: 'Explore the definition of Yoga as mind-control and the practice of Abhyasa and Vairagya from Chapter 1.',
    path: '/lab?tool=yoga-mind-control',
    books: ['yoga-sutras'],
    chapters: [1],
    topics: ['yoga', 'mind', 'practice', 'detachment', 'patanjali'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'bhagavata-bhakti-flow',
    name: 'Bhāgavata Bhakti Flow',
    description: 'A guided journey through the first 19 chapters of Canto 1, exploring the primary questions of the sages and the emergence of Srimad Bhagavatam.',
    path: '/lab?tool=bhagavata-bhakti-flow',
    books: ['bhagavata-purana'],
    chapters: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
    topics: ['bhagavatam', 'bhakti', 'canto-1', 'questions', 'sages'],
    available: true,
    isPrototype: false,
  },
  {
    id: 'vishnu-purana-cosmic-explorer',
    name: 'Cosmic Cycle Explorer',
    description: 'Explore the cycles of creation and dissolution.',
    path: '/lab?tool=vishnu-purana-cosmic-explorer',
    books: ['vishnu-purana'],
    chapters: [1, 2, 3, 4, 5, 6],
    topics: ['creation', 'cosmos'],
    available: true,
    isPrototype: false,
  },
];

/**
 * Return apps relevant to a given book and chapter.
 * Returns only available apps unless `includePrototypes` is true.
 */
export function getAppsForContext(
  bookSlug: string,
  chapterNumber?: number,
  options: { includePrototypes?: boolean } = {}
): LabAppEntry[] {
  return VEDIC_LABS_REGISTRY.filter(app => {
    if (!app.available) return false
    if (!options.includePrototypes && app.isPrototype) return false

    const bookMatch = app.books.length === 0 || app.books.includes(bookSlug)
    if (!bookMatch) return false

    if (chapterNumber && app.chapters && app.chapters.length > 0) {
      return app.chapters.includes(chapterNumber)
    }

    return true
  })
}

/**
 * Return apps matching any of the provided topic tags.
 */
export function getAppsByTopics(topics: string[]): LabAppEntry[] {
  const lower = topics.map(t => t.toLowerCase())
  return VEDIC_LABS_REGISTRY.filter(
    app => app.available && app.topics.some(t => lower.includes(t.toLowerCase()))
  )
}
