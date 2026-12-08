from difflib import SequenceMatcher

from app.models.analysis import AgreementComparison, ClauseChange
from app.services.clause_segmentation import segment_clauses


def _normalized_clause_text(text: str) -> str:
    return " ".join(text.lower().split())


def compare_agreements(
    original_text: str,
    revised_text: str,
) -> AgreementComparison:
    original_clauses = segment_clauses(original_text)
    revised_clauses = segment_clauses(revised_text)

    original_keys = [
        _normalized_clause_text(clause.text)
        for clause in original_clauses
    ]
    revised_keys = [
        _normalized_clause_text(clause.text)
        for clause in revised_clauses
    ]

    matcher = SequenceMatcher(
        a=original_keys,
        b=revised_keys,
        autojunk=False,
    )

    changes: list[ClauseChange] = []

    for tag, original_start, original_end, revised_start, revised_end in (
        matcher.get_opcodes()
    ):
        if tag == "equal":
            continue

        if tag == "delete":
            for clause in original_clauses[original_start:original_end]:
                changes.append(
                    ClauseChange(
                        change_type="removed",
                        old_clause=clause,
                    )
                )

        elif tag == "insert":
            for clause in revised_clauses[revised_start:revised_end]:
                changes.append(
                    ClauseChange(
                        change_type="added",
                        new_clause=clause,
                    )
                )

        elif tag == "replace":
            original_group = original_clauses[original_start:original_end]
            revised_group = revised_clauses[revised_start:revised_end]

            paired_count = min(len(original_group), len(revised_group))

            for index in range(paired_count):
                changes.append(
                    ClauseChange(
                        change_type="modified",
                        old_clause=original_group[index],
                        new_clause=revised_group[index],
                    )
                )

            for clause in original_group[paired_count:]:
                changes.append(
                    ClauseChange(
                        change_type="removed",
                        old_clause=clause,
                    )
                )

            for clause in revised_group[paired_count:]:
                changes.append(
                    ClauseChange(
                        change_type="added",
                        new_clause=clause,
                    )
                )

    return AgreementComparison(
        changes=changes,
        added_count=sum(change.change_type == "added" for change in changes),
        removed_count=sum(change.change_type == "removed" for change in changes),
        modified_count=sum(
            change.change_type == "modified" for change in changes
        ),
    )