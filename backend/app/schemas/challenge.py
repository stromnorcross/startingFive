from pydantic import BaseModel
from datetime import date


CATEGORY_DISPLAY = {
    "career_points": "Career Points",
    "career_assists": "Career Assists",
    "career_rebounds": "Career Rebounds",
    "career_3pm": "Career 3-Pointers Made",
    "career_blocks": "Career Blocks",
    "career_steals": "Career Steals",
}


class DailyChallengeSchema(BaseModel):
    id: int
    date: date
    category: str
    target_number: int
    display_name: str
    puzzle_number: int

    class Config:
        from_attributes = True

    @classmethod
    def from_orm_with_display(cls, obj):
        return cls(
            id=obj.id,
            date=obj.date,
            category=obj.category,
            target_number=obj.target_number,
            display_name=CATEGORY_DISPLAY.get(obj.category, obj.category),
            puzzle_number=obj.puzzle_number,
        )
