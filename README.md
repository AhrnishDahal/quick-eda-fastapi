# quick-eda-fastapi


## Why I Built This

Working with CSV files often meant switching between multiple tools—Excel for viewing, Python scripts for analysis, and various libraries for statistics. I wanted a single, fast solution that could handle everything in one place.My project-  DataDiscover processes datasets up to 100MB instantly and presents comprehensive analysis without the overhead of traditional tools.

## Upload CSV screen
<img width="944" height="509" alt="image" src="https://github.com/user-attachments/assets/66fa3cd6-8d1c-4cb3-b342-004326da019f" />


# Basic EDA done on uploaded csv file
<img width="897" height="492" alt="image" src="https://github.com/user-attachments/assets/38526239-eb1f-40c2-b57d-2aa1a6d80610" />
<img width="699" height="445" alt="image" src="https://github.com/user-attachments/assets/32a57e75-d422-4300-a751-c0aee276d5d2" />
<img width="928" height="493" alt="image" src="https://github.com/user-attachments/assets/c0322dbe-56b0-4e60-86d7-b87663ef0654" />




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


