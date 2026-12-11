# Little Planner

A lightweight, beautiful daily planner built with Python and Tkinter.

![Little Planner](image/logo.png)

## ✨ Features

- 🏠 **Home** — Quick overview of today's schedule with live clock
- ⏱️ **Timer** — Pomodoro-style focus sessions for study & exercise
- 📅 **Today** — Track water, sleep, mood & diary notes
- ✅ **To-Do** — Task management with categories & time slots
- 🎨 **Themes** — 4 beautiful themes (Light/Dark Pink/Blue)

## 📸 Screenshots

| Home | Timer | Today |
|------|-------|-------|
| ![Home](image/home_dog.png) | ![Timer](image/dog1.png) | ![Today](image/dog2.png) |

| To-Do | Themes |
|-------|--------|
| ![To-Do](image/dog1.png) | ![Themes](image/dog2.png) |

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/AylinAlizadehSiyami/Little_Planner.git
cd Little_Planner

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run
python main.py
```

## 📋 Requirements

- Python 3.8+
- tkinter (usually included with Python)
- pandas ≥ 1.5.0
- numpy ≥ 1.21.0
- pillow ≥ 9.0.0

## 📁 Project Structure

```
Little_Planner/
├── main.py              # Entry point
├── requirements.txt     # Dependencies
├── README.md           # This file
├── LICENSE             # MIT License
├── .gitignore          # Git ignore rules
└── image/              # Assets
    ├── logo.png        # App icon
    ├── home_dog.png    # Home page illustration
    ├── dog1.png        # Timer/Today illustrations
    ├── dog2.png        # To-Do/Themes illustrations
    └── emoji/          # Mood emojis
```

## 💡 Usage

1. Run `python main.py`
2. Navigate between pages using the top menu
3. **Home** — View live clock, date & quick actions
4. **Timer** — Switch between Study/Exercise modes, start/pause/reset
5. **Today** — Log water glasses, sleep hours, mood & diary
6. **To-Do** — Add tasks with date & time, check off completed
7. **Themes** — Pick from 4 color themes instantly
8. Data persists locally in `~/.little_planner/planner.json`

## 🎨 Themes Preview

| Light Pink | Light Blue | Dark Pink | Dark Blue |
|------------|------------|-----------|-----------|
| `#FFEFF5` | `#EAF4FF` | `#2A1F26` | `#1B2430` |
| `#E8608F` | `#4A90D9` | `#E8608F` | `#3F7FC7` |

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

**Built with ❤️ using Python & Tkinter**  
*Bachelor's Computer Engineering Project — Azad University*  
*Student: Aylin Alizadeh | Professor: Dr. Noori*