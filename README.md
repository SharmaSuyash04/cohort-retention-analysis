##  Problem Statement
Analyze customer retention patterns over time by grouping users into cohorts based on their first purchase and tracking repeat activity.

##  Data Used
Synthetic dataset containing:
- Customer ID  
- Order date (purchase timestamps)

##  Approach
- Converted transaction data into time-based cohorts using first purchase date  
- Calculated cohort index representing months since acquisition  
- Aggregated user activity to compute retention rates  
- Built cohort retention matrix and visualized patterns using a heatmap  

## Insights
- User retention declines over time across most cohorts  
- Initial months show highest repeat activity  
- Some cohorts retain users better, indicating differences in acquisition quality  
- Retention patterns highlight potential drop-off points in the customer lifecycle  