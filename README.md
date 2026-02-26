# ExcelMesh — Common Records Finder

Find common/matching records between two Excel files using Django.

---

## 🚀 Quick Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run database migrations
```bash
python manage.py migrate
```

### 3. Start the server
```bash
python manage.py runserver
```

### 4. Open your browser
Visit: **http://127.0.0.1:8000**

---

## 📋 How to Use

1. **Upload File A** — your first Excel file (.xlsx or .xls)
2. **Upload File B** — your second Excel file
3. **Choose match mode:**
   - **By column** — enter a column name that exists in both files (e.g. `Email`, `ID`, `ProductCode`)
   - **By all common columns** — auto-detects shared columns and matches on all of them
4. Click **Find Common Records**
5. View the results and **download** the output Excel file

---

## ✨ Features

- Upload 2 Excel files and find common/intersecting rows
- Match on a specific column or all shared columns
- Download results as a new `.xlsx` file
- Recent merge history on the home page
- Clean, modern UI with drag-and-drop file upload

---

## 🗂 Project Structure

```
excel_merger/
├── excel_merger/       # Django project settings
├── merger/             # Main app
│   ├── templates/      # HTML templates (base, index, result)
│   ├── migrations/     # DB migrations
│   ├── models.py       # MergeSession model
│   ├── views.py        # Upload, merge, download logic
│   └── urls.py         # URL routing
├── media/outputs/      # Generated output Excel files
├── manage.py
└── requirements.txt
```

---

## 🔧 Tech Stack

- **Django** — web framework
- **pandas** — data processing & intersection
- **openpyxl** — Excel read/write
