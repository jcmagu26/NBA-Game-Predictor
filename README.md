# 🏀 NBA Team Matchup Simulator

This project simulates NBA team matchups using team statistics and displays the results with a graphical interface built in **Tkinter**.  

It is split into two main files:  
- **`aa_Class.py`** → Defines an `NBA_Team` parent class and subclasses for each NBA team with initialized stats. Includes a `compare()` method to predict the winner between two teams.  
- **`aa_operate.py`** → Uses `Tkinter` to build a GUI where users can select two NBA teams, view their stats, and see the predicted winner along with team logos.  

---

## 📂 Files
- `aa_Class.py` → Defines all team classes and comparison logic  
- `aa_operate.py` → GUI application for comparing teams  
- `*.png` → Team logos used in the GUI (must be in the same directory)  

---

## 🎮 Features
- Compare **any two NBA teams** based on win %, rebounds, assists, turnovers, steals, blocks, ratings, and shooting percentage.  
- Randomness built in → adds unpredictability to simulate real matchups.  
- GUI displays:
  - Team stats in a scrollable table  
  - Logos of both teams  
  - Predicted winner

---

## 📊 Example Matchup
- Enter "Boston Celtics" and "Atlanta Hawks"
- Click Compare and see results

## 📌 Future Improvements
- Add live NBA data scraping instead of hard-coded stats  
- Include season-by-season comparisons  
- Allow multiple game simulations and win percentages  
