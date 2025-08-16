import pandas as pd
from fastapi import FastAPI, UploadFile, HTTPException
import io

# Allowed labels
VALID_LABELS = ["positive", "negative", "neutral"]

app = FastAPI(title="AI Data Annotation Helper")


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and clean dataset labels."""
    if "text" not in df.columns or "label" not in df.columns:
        raise ValueError("Dataset must have 'text' and 'label' columns")

    # Drop missing values
    df = df.dropna(subset=["text", "label"])

    # Fix invalid labels → mark as 'neutral'
    df.loc[~df["label"].isin(VALID_LABELS), "label"] = "neutral"

    return df


@app.post("/validate")
async def validate_dataset(file: UploadFile):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported")

    contents = await file.read()
    df = pd.read_csv(io.BytesIO(contents))

    try:
        cleaned = clean_dataset(df)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    output = cleaned.to_dict(orient="records")
    return {"cleaned_data": output}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
