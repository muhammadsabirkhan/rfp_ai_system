from dataclasses import dataclass
from typing import List, Dict

@dataclass
class ChecklistItem:
    department: str
    rule: str
    status: str       
    severity: str     
    reasoning: str
    impact: str
    evidence: str     

@dataclass
class CategoryScores:
    technical: int
    financial: int
    legal: int
    operations: int

@dataclass
class AnalysisResult:
    rfp_filename: str
    overall_decision: str
    fit_score: int
    risk_level: str
    critical_missing_items: int
    decision_reasoning: str
    decision_factors: List[str]    # NEW: Detailed step-by-step reasoning points
    category_scores: CategoryScores
    checklist: List[ChecklistItem]
    key_focus_areas: Dict[str, int]