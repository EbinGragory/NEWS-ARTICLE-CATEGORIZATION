# News Article Categorization Dashboard

This project demonstrates a news article categorization system with a web-based dashboard for visualization. The dashboard features a comprehensive tabbed interface with dataset loading, analysis capabilities, and category filtering options.

## Project Structure
```
├── backend/
│   ├── generate_data.py    # Sample data generator
│   ├── server.py           # Web server
│   └── project.scala       # Original Spark implementation
├── frontend/
│   └── dashboard.html      # Visualization dashboard
├── sample_dataset.json     # Example dataset for testing
├── comprehensive_dataset.json # Large diverse dataset for extensive testing
├── alternative_dataset.json # Dataset with alternative format
├── mixed_dataset.json      # Mixed format dataset for robustness testing
├── run_project.bat         # Run script for Windows
└── README.md               # This file
```

## Components

1. **Backend**: 
   - `generate_data.py` creates sample categorized news data
   - `server.py` serves the dashboard and data through HTTP
   - `project.scala` contains the original Apache Spark implementation (requires Spark environment)

2. **Frontend**: 
   - `dashboard.html` displays categorized articles using Chart.js with enhanced tabbed interface

## Features

### Overview Tab
- Key statistics (total articles, categories count, most common category, predictions made)
- Interactive bar chart showing category distribution

### Predictions Tab
- Text area for entering new article content
- "Classify Article" button to make predictions
- Results display with category classification
- Timestamp for each prediction
- Clear predictions functionality

### Articles Tab
- Complete list of all categorized articles
- Color-coded category badges for quick identification
- **Category filtering** to view articles by specific categories
- Clear filter option

### Dataset Tab
- Text area for entering custom datasets in JSON format
- File upload capability for JSON datasets (see sample datasets for format examples)
- Dataset statistics display
- Loaded dataset visualization
- **Category filtering** to view dataset articles by specific categories
- Clear filter option

### Analysis Tab
- Data analysis capabilities
- Category distribution analysis
- Visual representation of analysis concepts
- Run analysis and clear results functionality

## Sample Datasets

Several sample datasets are provided for testing:

- `sample_dataset.json`: Basic dataset with 8 articles
- `comprehensive_dataset.json`: Large dataset with 25 diverse articles
- `alternative_dataset.json`: Dataset using "predictedCategory" field instead of "category"
- `mixed_dataset.json`: Combination of both formats for robustness testing

## Running the Project

### Option 1: Using the Batch File (Windows)
Double-click on `run_project.bat` or run from command prompt:
```
run_project.bat
```

### Option 2: Manual Execution
1. Generate sample data:
   ```
   python backend/generate_data.py
   ```

2. Start the web server:
   ```
   python backend/server.py
   ```

## Viewing the Dashboard

1. After starting the server, open your browser
2. Navigate to: http://localhost:8080/
3. Explore the different tabs:
   - **Overview**: See statistics and category distribution
   - **Predictions**: Classify new articles
   - **Articles**: View all categorized articles (use filter to see specific categories)
   - **Dataset**: Load custom datasets (try uploading one of the sample datasets, then filter by category)
   - **Analysis**: Perform data analysis

## Stopping the Application

Press `Ctrl+C` in the command window to stop the server.