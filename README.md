# Scientific Plotting with Python

This repository provides a Python script (`plot.py`) to generate **publication-quality scientific graphs** with minimal effort.  
The code is designed for research use cases such as experimental data analysis and first-principles calculations.

---

## ✨ Key Features

- **Publication-ready formatting**  
  Scientific graphs used in papers and conferences follow strict rules for fonts, axes, and tick marks.  
  This script automates those adjustments, producing figures that meet academic standards without manual fine-tuning.

- **Customizable appearance**  
  Users can easily modify fonts, figure sizes, and tick settings to match their personal or journal requirements.

- **Curve fitting support**  
  Built-in functions (linear, Gaussian) and user-defined functions can be fitted to data via least-squares optimization.

- **Flexible input/output**  
  - Input: CSV / TSV data  
  - Output: PNG, EPS, PDF, and more

- **Integration with research tools**  
  Includes an optional parser for **Quantum ESPRESSO** band-structure outputs, enabling direct visualization of first-principles calculations.

---

## 📂 Repository Structure
```
.
├── plot.py              # Main plotting script
├── data/                # Input data files (CSV, QE outputs, etc.)
│   └── sample.csv
├── graph/               # Output figures
│   └── sample.png
│   └── sample.eps
├── README.md            # Project description
├── requirements.txt     # Python dependencies
├── .gitignore           # Git ignore settings
└── LICENSE              # License information
```

---

## 🚀 Usage

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/scientific-plotting.git
   cd scientific-plotting
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the script:
   ```bash
   python plot.py
   ```

4. Figures will be saved in the `graph/` directory.

---

## 📊 Example

Input (`./data/sample.csv`):
```text
x, y1, y2, z
0.0, 0.1, 0.2, 0.3
0.5, 0.4, 0.5, 0.6
...
```

Output:  
- `graph/sample.png`  
- `graph/sample.eps`

---

## ⚙️ Requirements
- Python 3.8+
- NumPy
- SciPy
- Matplotlib

---

## 📄 License
This project is released under the MIT License.
