# Gene Expression Data Analysis

## Overview
This project analyzes gene expression data from control and treated samples using Python. The goal was to identify genes that are upregulated or downregulated in response to treatment.

## Objective
To perform basic biological data analysis by comparing gene expression levels between experimental groups and identifying significant changes.

## Tools Used
- Python
- pandas
- matplotlib

## Workflow
1. Loaded gene expression data from a CSV file
2. Calculated average expression values across replicates
3. Computed fold change and expression differences between control and treated samples
4. Ranked genes based on magnitude of change
5. Visualized results using a bar plot

## Results
- Identified genes with increased expression (e.g., MYC, TP53)
- Identified genes with decreased expression (e.g., KRAS, PTEN)
- Visualized gene expression changes to highlight treatment impact

## Files
- `gene_expression_analysis.py` — main analysis script  
- `gene_expression_data.csv` — input dataset  
- `gene_expression_results.csv` — processed results  
- `gene_expression_barplot.png` — visualization output  

## Key Takeaway
This project demonstrates the ability to work with biological datasets using Python, perform data analysis, and generate interpretable visualizations.
