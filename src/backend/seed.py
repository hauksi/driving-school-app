#!/usr/bin/env python3
"""
Database seeding script for Icelandic Driving Theory Test App.

Single source of truth
----------------------
Questions and categories are loaded from
``icelandic_driving_theory_test.json`` (the official spec/data file):

* ``question_categories`` -> Category rows
* ``sample_questions``    -> Question rows  (the full curated 50-question bank)

The per-category ``question_count`` values in the JSON reconcile with the number
of questions actually seeded (declared == actual).

``icelandic_road_signs.csv`` -> RoadSign rows (Regulation 250/2024 sign catalogue).
"""
import json
import csv
from datetime import datetime
from pathlib import Path

from sqlmodel import Session, select, SQLModel
from database import sync_engine, SyncSessionLocal
from models import Category, Question, RoadSign, User, DifficultyLevel
from auth import get_password_hash


# Paths to data files.
# This file lives in <repo>/src/backend/, the data files in <repo>/data/.
REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data"
QUESTIONS_JSON = DATA_DIR / "icelandic_driving_theory_test.json"
ROAD_SIGNS_CSV = DATA_DIR / "icelandic_road_signs.csv"


def _norm(name: str) -> str:
    """Normalise a category name for tolerant matching."""
    return " ".join(str(name).strip().lower().split())


def load_categories_from_json(session: Session) -> dict:
    """Load categories from the JSON file and return a mapping of name->id."""
    with open(QUESTIONS_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    category_map = {}
    by_norm = {}

    for cat_data in data.get("question_categories", []):
        existing = session.exec(
            select(Category).where(Category.name == cat_data["category"])
        ).first()

        if existing:
            category_map[cat_data["category"]] = existing.id
            by_norm[cat_data["category"]] = existing.id
            by_norm[_norm(cat_data["category"])] = existing.id
            continue

        category = Category(
            name=cat_data["category"],
            name_icelandic=cat_data["icelandic"],
            question_count=cat_data["question_count"],
            topics=json.dumps(cat_data["topics"]),
            focus=cat_data["focus"],
        )
        session.add(category)
        session.flush()
        category_map[cat_data["category"]] = category.id
        by_norm[cat_data["category"]] = category.id
        by_norm[_norm(cat_data["category"])] = category.id

    session.commit()
    print(f"Loaded {len(category_map)} categories")
    return by_norm


def load_questions_from_json(session: Session, category_map: dict) -> int:
    """Load questions from the JSON ``sample_questions`` bank.

    Categories are matched by exact name first, then by a normalised
    (case/whitespace-insensitive) fallback. Duplicate questions within a
    category are skipped.
    """
    with open(QUESTIONS_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    questions_loaded = 0
    skipped = []

    for q_data in data.get("sample_questions", []):
        category_name = q_data["category"]
        category_id = category_map.get(category_name) or category_map.get(_norm(category_name))

        if not category_id:
            skipped.append(category_name)
            continue

        question_text = q_data["question"]
        existing = session.exec(
            select(Question).where(
                Question.category_id == category_id,
                Question.question == question_text,
            )
        ).first()
        if existing:
            continue

        image_ref = q_data.get("image_ref")
        if image_ref in (None, "", "N/A"):
            image_ref = None

        session.add(Question(
            category_id=category_id,
            question=question_text,
            image_ref=image_ref,
            answer=bool(q_data["answer"]),
            explanation=q_data["explanation"],
            difficulty=DifficultyLevel.MEDIUM,
        ))
        questions_loaded += 1

    session.commit()
    print(f"Loaded {questions_loaded} questions from JSON bank")
    if skipped:
        print(f"  WARNING: skipped {len(skipped)} questions with unknown categories: {sorted(set(skipped))}")
    return questions_loaded


def load_road_signs_from_csv(session: Session) -> int:
    """Load road signs from the CSV file."""
    signs_loaded = 0

    with open(ROAD_SIGNS_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            existing = session.exec(
                select(RoadSign).where(RoadSign.code == row["code"])
            ).first()
            if existing:
                continue

            session.add(RoadSign(
                series=row["series"],
                code=row["code"],
                name_icelandic=row["name_icelandic"],
                name_en=row["name_en"],
                description=row["description"],
                shape=row["shape"],
                colors=row["colors"],
            ))
            signs_loaded += 1

    session.commit()
    print(f"Loaded {signs_loaded} road signs")
    return signs_loaded


def create_admin_user(session: Session):
    """Create default admin user."""
    admin_email = "admin@example.com"

    existing = session.exec(select(User).where(User.email == admin_email)).first()
    if existing:
        print("Admin user already exists")
        return

    session.add(User(
        email=admin_email,
        hashed_password=get_password_hash("admin123"),
        is_admin=True,
        is_active=True,
    ))
    session.commit()
    print("Created admin user: admin@example.com / admin123")


def create_demo_user(session: Session):
    """Create a demo user for testing."""
    demo_email = "demo@example.com"

    existing = session.exec(select(User).where(User.email == demo_email)).first()
    if existing:
        print("Demo user already exists")
        return

    session.add(User(
        email=demo_email,
        hashed_password=get_password_hash("demo123"),
        is_admin=False,
        is_active=True,
    ))
    session.commit()
    print("Created demo user: demo@example.com / demo123")


def update_category_question_counts(session: Session):
    """Recompute question_count for every category from the actual rows."""
    from sqlmodel import func

    categories = session.exec(select(Category)).all()
    for cat in categories:
        count = session.exec(
            select(func.count(Question.id)).where(Question.category_id == cat.id)
        ).one()
        cat.question_count = count
        session.add(cat)

    session.commit()
    print("Updated category question counts")


def main():
    print("Starting database seeding...")

    # Drop and recreate tables to ensure a clean, deterministic seed
    SQLModel.metadata.drop_all(sync_engine)
    SQLModel.metadata.create_all(sync_engine)

    with SyncSessionLocal(sync_engine) as session:
        category_map = load_categories_from_json(session)
        load_questions_from_json(session, category_map)
        load_road_signs_from_csv(session)
        create_admin_user(session)
        create_demo_user(session)
        update_category_question_counts(session)

    print("Database seeding completed!")


if __name__ == "__main__":
    main()
