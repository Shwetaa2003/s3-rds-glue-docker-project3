# Project 3: S3-RDS-Glue-Docker Pipeline with Fallback

Author: Shweta
Bucket: student-data-bucket-shweta-2025

# Architecture
1.  **S3:** Reads `students.csv`
2.  **RDS:** Tries to connect to MySQL (studentdb)
3.  **Fallback Glue:** If RDS fails, creates Glue Database `student_glue_db` and table `students_fallback`
4.  **Docker:** App runs inside container

## Files
- `app.py` - Main pipeline logic
- `Dockerfile` - Container config
- `requirements.txt` - Python dependencies
- `students.csv` - Sample data

## How to Run
```bash
docker build -t project3 .
docker run project3
