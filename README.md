Gurgaon Real Estate Data Analysis

This project is a basic data analysis of Gurgaon real estate data using Python.
The goal was not to build a complex model, but to explore the dataset and answer practical questions related to property pricing.

What I Tried to Find

Instead of just plotting graphs, I focused on questions like:

Which is the most expensive flat in the dataset?
Which locality has the highest average price?
Which area has the highest rate per square foot?
Do ready-to-move properties cost more than under-construction ones?
Does RERA approval affect pricing?
How does area impact price?
Which BHK configuration is most expensive on average?
Which property type is the costliest?
Do some builders consistently price higher?
Are larger homes always more expensive per sq. ft.?
Dataset
Gurgaon (Gurugram) real estate dataset (CSV)
Contains fields like price, area, locality, BHK, builder name, property type, etc.
What I Did
Cleaned column names (removed spaces, lowercase formatting)
Removed duplicate rows
Converted price, area, and rate per sqft into numeric format
Cleaned categorical columns (status, flat type, RERA approval)
Key Observations
The most expensive property is a 6 BHK in DLF Camellias (~₹122 Cr)
Baliawas has the highest average property prices
Ready-to-move properties are generally more expensive
Non-RERA approved properties showed higher prices in this dataset (unexpected)
Penthouses are the most expensive property type on average
Price increases with area, but rate per sq. ft. doesn’t always follow the same pattern
Some builders consistently appear in the high-price range
Larger homes are not always more expensive per sq. ft.
Tools Used
Python
Pandas
Matplotlib
Seaborn
Conclusion

This was mainly an exploratory analysis project.
The interesting part was seeing how some common assumptions don’t always hold true when you actually look at the data.

How to Run

Install dependencies:

pip install pandas matplotlib seaborn

Run the script:

python main.py
