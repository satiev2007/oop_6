import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QComboBox, QMessageBox, QGridLayout
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class BMICalculator(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("BMI Calculator")
        self.resize(600, 400)  # адаптивный размер
        self.setStyleSheet("background-color: #f2f2f2;")
        self.initUI()

    def initUI(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        title = QLabel("BMI Calculator")
        title.setFont(QFont("Arial", 18, QFont.Bold))
        title.setAlignment(Qt.AlignLeft)
        main_layout.addWidget(title)

        input_panel = QWidget()
        input_panel.setStyleSheet("""
            background-color: #d9d9d9;
            border-radius: 6px;
            padding: 15px;
        """)

        grid = QGridLayout()
        grid.setHorizontalSpacing(20)
        grid.setVerticalSpacing(12)

        units_label = QLabel("Units:")
        self.unit_combo = QComboBox()
        self.unit_combo.addItems(["Metric", "Imperial"])
        self.unit_combo.setMinimumWidth(150)

        grid.addWidget(units_label, 0, 0)
        grid.addWidget(self.unit_combo, 0, 1)

        weight_label = QLabel("Weight:")
        self.weight_input = QLineEdit()
        self.weight_input.setMinimumWidth(150)
        self.weight_unit = QLabel("kg")

        grid.addWidget(weight_label, 1, 0)
        grid.addWidget(self.weight_input, 1, 1)
        grid.addWidget(self.weight_unit, 1, 2)

        height_label = QLabel("Height:")
        self.height_input = QLineEdit()
        self.height_input.setMinimumWidth(150)
        self.height_unit = QLabel("cm")

        grid.addWidget(height_label, 2, 0)
        grid.addWidget(self.height_input, 2, 1)
        grid.addWidget(self.height_unit, 2, 2)

        input_panel.setLayout(grid)
        main_layout.addWidget(input_panel)

        self.calculate_btn = QPushButton("Calculate BMI")
        self.calculate_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-size: 14px;
                padding: 8px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.calculate_btn.clicked.connect(self.calculate_bmi)

        main_layout.addWidget(self.calculate_btn)

        result_layout = QHBoxLayout()

        result_text = QLabel("Your BMI:")
        result_text.setFont(QFont("Arial", 12))

        self.result_value = QLabel("0.0")
        self.result_value.setFont(QFont("Arial", 20, QFont.Bold))
        self.result_value.setAlignment(Qt.AlignCenter)
        self.result_value.setStyleSheet("""
            background-color: #2ecc71;
            color: white;
            padding: 10px;
            border-radius: 4px;
        """)

        result_layout.addWidget(result_text)
        result_layout.addWidget(self.result_value)

        main_layout.addLayout(result_layout)

        category_layout = QHBoxLayout()

        self.categories = {
            "Underweight": QLabel("Underweight\n<18.5"),
            "Normal": QLabel("Normal weight\n18.5 - 25"),
            "Overweight": QLabel("Overweight\n25 - 30"),
            "Obese": QLabel("Obese\n>30")
        }

        colors = {
            "Underweight": "#f39c12",
            "Normal": "#2ecc71",
            "Overweight": "#e67e22",
            "Obese": "#e74c3c"
        }

        for key in self.categories:
            label = self.categories[key]
            label.setAlignment(Qt.AlignCenter)
            label.setStyleSheet(f"""
                background-color: {colors[key]};
                color: white;
                padding: 10px;
                border-radius: 3px;
            """)
            category_layout.addWidget(label)

        main_layout.addLayout(category_layout)

        self.setLayout(main_layout)

        self.unit_combo.currentIndexChanged.connect(self.update_units)
    def update_units(self):
        if self.unit_combo.currentText() == "Metric":
            self.weight_unit.setText("kg")
            self.height_unit.setText("cm")
        else:
            self.weight_unit.setText("lbs")
            self.height_unit.setText("in")
    def calculate_bmi(self):
        try:
            weight = float(self.weight_input.text())
            height = float(self.height_input.text())

            if weight <= 0 or height <= 0:
                raise ValueError

            if self.unit_combo.currentText() == "Metric":
                height_m = height / 100
                bmi = weight / (height_m ** 2)
            else:
                bmi = (weight * 703) / (height ** 2)

            bmi = round(bmi, 1)
            self.result_value.setText(str(bmi))

            self.update_color(bmi)

        except ValueError:
            QMessageBox.warning(self, "Error", "Please enter valid positive numbers.")

    def update_color(self, bmi):
        if bmi < 18.5:
            color = "#f39c12"
        elif bmi < 25:
            color = "#2ecc71"
        elif bmi < 30:
            color = "#e67e22"
        else:
            color = "#e74c3c"

        self.result_value.setStyleSheet(f"""
            background-color: {color};
            color: white;
            padding: 10px;
            border-radius: 4px;
        """)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BMICalculator()
    window.show()
    sys.exit(app.exec_())