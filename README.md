# Student Scores Analyzer

A Python script that analyzes student test scores from a CSV file and generates statistical summaries in JSON format.

## Overview

This tool reads student grade data from a CSV file, calculates class averages and extrema for each subject, and outputs the results to both console and a JSON file.

## Features

- **CSV Parsing**: Reads student names and scores from structured CSV data
- **Statistical Analysis**: Calculates averages, maximum, and minimum scores per subject
- **Multiple Parsing Methods**: Supports both column-based and row-based data access
- **JSON Output**: Exports summary statistics to a formatted JSON file

## Requirements

- Python 3.x
- No external dependencies (uses standard library only)

## Input Format

The script expects a CSV file named `student_scores.csv` with the following structure:

```csv
Name,Math,Science,English
Alice,85,90,88
Bob,92,87,91
Charlie,78,85,82
```

## Usage

Run the script from the command line:

```bash
python student_scores_analyzer.py
```

## Output

The script generates:

1. **Console output**: Displays parsed data and summary statistics
2. **JSON file** (`scores_summary.json`): Contains:
   - All student names
   - Class averages for Math, Science, and English
   - Maximum and minimum scores for each subject

### Example Output

```json
{
    "Student's Names ": "Alice, Bob, Charlie",
    "Math Class Average ": "85.00",
    "Science Class Average ": "87.33",
    "English Class Average ": "87.00",
    "Math, Sci, Eng Max ": "92, 90, 91",
    "Math, Sci, Eng Min ": "78, 85, 82"
}
```

## Functions

- `parse_columns(filename)`: Extracts data organized by subject columns
- `parse_rows(filename)`: Converts data into row-based dictionary format
- `average(subject_list)`: Calculates mean score for a subject
- `max_and_min(subject_list)`: Returns highest and lowest scores for a subject

## License

This project is open source and available for educational purposes.
