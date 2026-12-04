import json
import os
import sys
from enum import Enum
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import BaseModel

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    sys.exit("Missing GEMINI_API_KEY in .env")

client = genai.Client(api_key=api_key)


class Domain(str, Enum):
    BACKEND = "Backend"
    FRONTEND = "Frontend"
    AI_ML = "AI/ML"
    CLOUD_DEVOPS = "Cloud/DevOps"
    OTHER = "Other"


class CandidateProfile(BaseModel):
    name: str
    email: str
    skills: list[str]
    experience_years: float
    primary_domain: Domain


resumes = [
    """
    Anirudh Malu
    Email: anirudh@gmail.com
    Summary: Backend engineer with 4.5 years of experience building REST APIs and microservices.
    Skills: Python, FastAPI, PostgreSQL, Docker, Redis
    """,
    """
    HEY!! I'm Rohan Sharma - reach me at anirudh.malu@gmail.com
    been doing React, TypeScript, Next.js & Tailwind CSS for like 2 yrs now...
    also touched Figma a bit. looking for frontend roles!
    """,
    """
    Name - Arjun  | Contact: arjun.mehta@cloudops.io
    3 years working on AWS (EC2, S3, EKS), Terraform, Kubernetes, CI/CD pipelines with GitHub Actions & Linux.
    """,
]

config = types.GenerateContentConfig(
    response_mime_type="application/json",
    response_schema=CandidateProfile,
)

for i, resume in enumerate(resumes, 1):
    prompt = f"Extract the candidate profile from this resume:\n{resume}"
    try:
        res = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=config,
        )
    except errors.ServerError:
        res = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=config,
        )
    data = json.loads(res.text)
    print(f"--- Resume {i} ---")
    print(json.dumps(data, indent=2))
    print()
