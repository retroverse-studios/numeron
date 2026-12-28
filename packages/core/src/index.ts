export type {
  NumerologySystem,
  NumberResult,
  Interpretation,
  ProfileInput,
  NumerologyProfile,
  TextAnalysis,
  MagicSquareAnalysis,
  SudokuAnalysis,
} from './types.js';

// Systems
export * as pythagorean from './systems/pythagorean.js';
export * as chaldean from './systems/chaldean.js';
export * as kabbalistic from './systems/kabbalistic.js';
export * as loshu from './systems/loshu.js';
export * as abjad from './systems/abjad.js';

// Core utilities
export { reduceNumber, isMasterNumber, digitSum } from './utils/reduce.js';
export {
  sanitizeName,
  sanitizeDate,
  sanitizeAddress,
  sanitizeText,
  parseSharePayload,
  encodeSharePayload,
} from './utils/sanitize.js';
export { parseAtariLink } from './utils/atari-link.js';
export type { AtariReading } from './utils/atari-link.js';

// Profile generation
export { generateProfile, generateAllSystemProfiles } from './profile.js';

// Text analysis (Decode mode)
export { analyzeText, famousTexts } from './text-analysis.js';

// Explorers
export {
  analyzeMagicSquare,
  preloadedSquares,
  LO_SHU,
  DURER,
  AGRIPPA_5,
  JUPITER,
  analyzeSudoku,
  parseSudokuString,
  FIBONACCI_MOD9_CYCLE,
  fibonacciWithReductions,
  verifyFibMod9Properties,
  fibClockPositions,
  PHI_FACTS,
  constants,
  reduceUserConstant,
  KAPREKAR_CONSTANT,
  KAPREKAR_REDUCTION,
  kaprekarProcess,
  POWERS_OF_2_MOD9,
  powersOf2,
  CYCLIC_NUMBER,
  cyclicNumberMultiples,
  TESLA_PATTERN,
  companyProfiles,
  analyzeCompany,
  companiesBySector,
  countryProfiles,
  analyzeCountry,
  countriesByContinent,
} from './explorers/index.js';
export type { ConstantEntry, CompanyProfile, CountryProfile } from './explorers/index.js';

// Content
export {
  interpretations,
  microDisclaimers,
  DISCLAIMER_BANNER,
  PDF_FOOTER_DISCLAIMER,
  PDF_COVER_NOTICE,
  aboutSections,
  easterEggs,
  nameReaches33,
  chaosInterpretations,
  culturalContexts,
  NARRATORS,
  NARRATOR_OPTIONS,
  voicedInterpretation,
} from './interpretations/index.js';
export type {
  AboutSection,
  EasterEgg,
  CulturalContext,
  NarratorId,
  VoicedLenses,
} from './interpretations/index.js';

// AI reading (live mode — user's own key, browser-direct)
export { VOICES, DEFAULT_AI_MODEL, buildReadingPrompt, aiReading, aiProvenance } from './ai.js';
export type { AiOptions } from './ai.js';

// Insights (session stats, did-you-know facts)
export { didYouKnowFacts, generateSessionStats } from './insights/index.js';
export type { SessionStats } from './insights/index.js';
