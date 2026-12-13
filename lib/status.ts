/**
 * The one place the UI reads project status from (STATUS-001).
 * Source: data/project-status.json, written by scripts/pipeline/project_status.py at milestones only.
 * Do not hard-code counts in pages; read them here.
 */
import status from '../data/project-status.json'

export interface ProjectStatus {
  schema: number
  as_of: string
  milestone: string
  version: string
  books: {
    total: number
    by_stage: Record<'GOLD' | 'SILVER' | 'BRONZE' | 'DRAFT' | 'NOT STARTED', number>
    stage_verses: Record<'GOLD' | 'SILVER' | 'BRONZE' | 'DRAFT' | 'NOT STARTED', number>
    gold: string[]
    gold_verses: number
    verses_served: number
    verses_verified: number
  }
  labs: { count: number }
  backlog: { items: number; done: number; in_branch: number; blocked: number; open: number; other: number }
  sources: { active: number; refused: number }
}

export const PROJECT_STATUS: ProjectStatus = status as ProjectStatus
