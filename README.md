BMI Calculator (PyQt5)
Description
This is a simple BMI Calculator application made with PyQt5.
The program allows the user to enter their weight and height, choose the measurement system (Metric or Imperial), and calculate their Body Mass Index (BMI).
The application also shows the BMI category based on standard health guidelines.
Features
Enter weight and height
Choose units (Metric or Imperial)
Calculate BMI
Display BMI result
Show BMI category:
Underweight
Normal
Overweight
Obese
Color changes depending on BMI result

BMI Formula
Metric:
BMI = weight (kg) / height (m)^2

Imperial:
BMI = (weight × 703) / height (inches)^2
BMI Categories

Underweight: less than 18.5
Normal: 18.5 – 24.9
Overweight: 25 – 29.9
Obese: 30 or greater

How to Run
Install PyQt5:
pip install PyQt5

Run the program:
python bmi_calculator.py
Example

Weight: 70 kg
Height: 170 cm

Result:
BMI: 24.2
Category: Normal