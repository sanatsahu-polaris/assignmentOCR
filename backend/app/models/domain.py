from sqlalchemy import Column, Integer, String, JSON, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from sqlalchemy import Enum
from app.database import Base

class AssignmentStatus(str, enum.Enum):
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    ARCHIVED = "ARCHIVED"

class SubmissionStatus(str, enum.Enum):
    UPLOADED = "UPLOADED"
    EVALUATING = "EVALUATING"
    NEEDS_REVIEW = "NEEDS_REVIEW"
    APPROVED = "APPROVED"
    PUBLISHED = "PUBLISHED"
    FAILED = "FAILED"

class Assignment(Base):
    __tablename__ = "assignments"

    id = Column(String, primary_key=True, index=True)
    course_id = Column(String, index=True)
    title = Column(String)
    subject = Column(String)
    version = Column(Integer, default=1)
    status = Column(Enum(AssignmentStatus), default=AssignmentStatus.DRAFT)
    created_at = Column(DateTime, default=datetime.utcnow)

    questions = relationship("Question", back_populates="assignment")
    submissions = relationship("Submission", back_populates="assignment")


class Question(Base):
    __tablename__ = "questions"

    id = Column(String, primary_key=True, index=True)
    assignment_id = Column(String, ForeignKey("assignments.id"))
    sequence = Column(Integer)
    text = Column(String)
    max_marks = Column(Integer)
    question_type = Column(String) # MATH, DATA_SCIENCE, THEORY
    expected_answer = Column(String)
    evaluation_strategy = Column(String)

    assignment = relationship("Assignment", back_populates="questions")
    rubric = relationship("Rubric", uselist=False, back_populates="question")


class Rubric(Base):
    __tablename__ = "rubrics"

    id = Column(String, primary_key=True, index=True)
    question_id = Column(String, ForeignKey("questions.id"))
    version = Column(Integer, default=1)
    criteria = Column(JSON) # List of criteria dictionaries
    partial_credit_rules = Column(String)

    question = relationship("Question", back_populates="rubric")


class Submission(Base):
    __tablename__ = "submissions"

    id = Column(String, primary_key=True, index=True)
    student_id = Column(String, index=True)
    assignment_id = Column(String, ForeignKey("assignments.id"))
    file_uri = Column(String)
    status = Column(Enum(SubmissionStatus), default=SubmissionStatus.UPLOADED)
    submitted_at = Column(DateTime, default=datetime.utcnow)

    assignment = relationship("Assignment", back_populates="submissions")
    evaluations = relationship("Evaluation", back_populates="submission")


class Evaluation(Base):
    __tablename__ = "evaluations"

    id = Column(String, primary_key=True, index=True)
    submission_id = Column(String, ForeignKey("submissions.id"))
    question_id = Column(String, ForeignKey("questions.id"))
    suggested_marks = Column(Integer, nullable=True)
    confidence_signal = Column(String, nullable=True)
    status = Column(String) # e.g., EVALUATING, NEEDS_REVIEW, APPROVED
    evidence = Column(JSON, nullable=True)
    feedback = Column(String, nullable=True)
    final_marks = Column(Integer, nullable=True)

    submission = relationship("Submission", back_populates="evaluations")
