# Day 04 - Structured Outputs with Pydantic

Extracts structured candidate profiles from resume text into validated JSON using `pydantic` and `google-genai`.

## How to run

```bash
pip install -r requirements.txt
cp .env.example .env
```

Add your Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey) to `.env`, then run:

```bash
python main.py
```

## Sample output

```json
--- Resume 1 ---
{
  "name": "Anirudh Malu",
  "email": "anirudh@gmail.com",
  "skills": [
    "Python",
    "FastAPI",
    "PostgreSQL",
    "Docker",
    "Redis"
  ],
  "experience_years": 4.5,
  "primary_domain": "Backend"
}

--- Resume 2 ---
{
  "name": "Rohan Sharma",
  "email": "anirudh.malu@gmail.com",
  "skills": [
    "React",
    "TypeScript",
    "Next.js",
    "Tailwind CSS",
    "Figma"
  ],
  "experience_years": 2,
  "primary_domain": "Frontend"
}

--- Resume 3 ---
{
  "name": "Arjun",
  "email": "arjun.mehta@cloudops.io",
  "skills": [
    "AWS",
    "EC2",
    "S3",
    "EKS",
    "Terraform",
    "Kubernetes",
    "CI/CD",
    "GitHub Actions",
    "Linux"
  ],
  "experience_years": 3,
  "primary_domain": "Cloud/DevOps"
}
```
