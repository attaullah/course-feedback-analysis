"""Configuration constants for the feedback analysis app."""

LIKERT_MAP = {
    "Strongly Agree": 5, "Agree": 4, "Uncertain": 3, "Neutral": 3,
    "Disagree": 2, "Strongly Disagree": 1, "Stronmgly Disagree": 1, "Disagre": 2
}

WEIGHTS = {
    "Objectives": 0.15, "Contribution": 0.10, "Environment": 0.10,
    "Resources": 0.10, "Delivery": 0.20, "Assessment": 0.15,
    "Instructor": 0.15, "Practical": 0.05
}

SECTION_KEYS = {
    "Objectives": "CORE QUESTIONS",
    "Contribution": "Student Contribution",
    "Environment": "Learning Environment",
    "Resources": "Learning Resources",
    "Delivery": "Quality of Delivery",
    "Assessment": "Assessment",
    "Instructor": "Instructor / Teaching Assistant",
    "Practical": "Practical"
}

COURSE_COLUMNS = ["course1", "course3", "course5", "course7"]

OPEN_ENDED_KEYWORDS = ["best features", "improved by", "General comment", "feedback"]

GRADE_THRESHOLDS = {"Excellent": 80, "Good": 65}

APP_TITLE = "📊 QEC Course Feedback Intelligence"
UNIVERSITY = "The Shaikh Ayaz University, Shikarpur"
DEPARTMENT = "Department of Computer Science"
