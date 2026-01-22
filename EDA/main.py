from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import polars as pl
from pathlib import Path
import json
from typing import Dict, Any

app = FastAPI(title="CSV EDA Analyzer")

# Setup templates
templates = Jinja2Templates(directory="templates")

# Maximum file size (100MB)
MAX_FILE_SIZE = 100 * 1024 * 1024


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Render the main page"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze")
async def analyze_csv(file: UploadFile = File(...)):
    """Analyze uploaded CSV file and return EDA results"""
    
    # Validate file type
    if not file.filename.endswith('.csv'):
        return JSONResponse(
            status_code=400,
            content={"error": "Please upload a valid CSV file"}
        )
    
    # Read file content
    try:
        contents = await file.read()
        
        # Validate file size
        if len(contents) > MAX_FILE_SIZE:
            return JSONResponse(
                status_code=400,
                content={"error": "File size exceeds 100MB limit"}
            )
        
        # Validate non-empty
        if len(contents) == 0:
            return JSONResponse(
                status_code=400,
                content={"error": "File is empty"}
            )
        
        # Load CSV with Polars
        df = pl.read_csv(contents)
        
        # Perform EDA
        eda_results = perform_eda(df, len(contents), file.filename)
        
        return JSONResponse(content=eda_results)
        
    except Exception as e:
        return JSONResponse(
            status_code=400,
            content={"error": f"Error processing file: {str(e)}"}
        )


def perform_eda(df: pl.DataFrame, file_size: int, filename: str) -> Dict[str, Any]:
    """Perform exploratory data analysis on the dataframe"""
    
    # Dataset Overview
    overview = {
        "filename": filename,
        "rows": df.height,
        "columns": df.width,
        "file_size": format_file_size(file_size)
    }
    
    # Column Summary
    columns_summary = []
    for col in df.columns:
        col_data = df[col]
        columns_summary.append({
            "name": col,
            "type": str(col_data.dtype),
            "null_count": col_data.null_count(),
            "non_null_count": df.height - col_data.null_count()
        })
    
    # Numeric Statistics
    numeric_cols = df.select(pl.col(pl.NUMERIC_DTYPES))
    numeric_stats = []
    
    if numeric_cols.width > 0:
        for col in numeric_cols.columns:
            col_data = df[col]
            stats = {
                "column": col,
                "count": col_data.drop_nulls().len(),
                "mean": round(col_data.mean(), 4) if col_data.mean() is not None else None,
                "min": round(col_data.min(), 4) if col_data.min() is not None else None,
                "max": round(col_data.max(), 4) if col_data.max() is not None else None,
                "std": round(col_data.std(), 4) if col_data.std() is not None else None
            }
            numeric_stats.append(stats)
    
    # Sample Data (first 5 rows)
    sample_data = {
        "columns": df.columns,
        "rows": df.head(5).rows()
    }
    
    return {
        "overview": overview,
        "columns_summary": columns_summary,
        "numeric_stats": numeric_stats,
        "sample_data": sample_data
    }


def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


@app.post("/download-report")
async def download_report(file: UploadFile = File(...)):
    """Generate and return EDA report as JSON"""
    try:
        contents = await file.read()
        df = pl.read_csv(contents)
        eda_results = perform_eda(df, len(contents), file.filename)
        
        return JSONResponse(
            content=eda_results,
            headers={
                "Content-Disposition": f"attachment; filename=eda_report_{file.filename.replace('.csv', '')}.json"
            }
        )
    except Exception as e:
        return JSONResponse(
            status_code=400,
            content={"error": f"Error generating report: {str(e)}"}
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)