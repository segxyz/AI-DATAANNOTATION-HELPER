# AI Data Annotation Helper (Python + FastAPI)

A simple tool for validating and cleaning AI dataset annotations.

## Features
- ✅ Validate that labels are only in `["positive", "negative", "neutral"]`
- ✅ Remove missing values
- ✅ Replace invalid labels with `neutral`
- ✅ API endpoint for uploading CSV files

## Setup
```bash
pip install -r requirements.txt
uvicorn main:app --reload
