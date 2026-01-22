# quick-eda-fastapi


## Why I Built This

Working with CSV files often meant switching between multiple tools—Excel for viewing, Python scripts for analysis, and various libraries for statistics. I wanted a single, fast solution that could handle everything in one place.My project-  DataDiscover processes datasets up to 100MB instantly and presents comprehensive analysis without the overhead of traditional tools.

## Core Features

**Fast Data Processing**  
Uses Polars instead of Pandas for 5-10x faster CSV parsing and analysis. Tested with datasets containing tens of thousands of rows.

**Complete Statistical Overview**  
- Automatic data type detection
- Missing value analysis
- Distribution statistics (mean, std, min, max)
- Column-by-column breakdown

**Modern Interface**  
Clean, responsive design that works on any device. Drag-and-drop upload, smooth transitions, and real-time feedback.

**Export Capabilities**  
Download complete analysis reports as JSON for further processing or record-keeping.



## Technical Architecture

**Backend**: FastAPI for async request handling  
**Data Processing**: Polars for high-performance DataFrame operations  
**Frontend**: Vanilla JavaScript (no frameworks for minimal overhead)  
**Templating**: Jinja2 for server-side rendering

## Limitations

- Maximum file size: 100MB (configurable in `main.py`)
- CSV format only (no Excel, TSV, or other formats)
- No data persistence, files are processed in memory only
- Basic statistics only (no advanced ML or visualizations)


## Future Improvements

Planned features for upcoming releases:
-  Support for Excel files (.xlsx)
-  Interactive charts and visualizations
-  Correlation matrix for numeric columns
-  Categorical data frequency analysis
-  CSV cleaning and preprocessing tools
-  Batch file processing


