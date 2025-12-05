# CodeClimb 🧗🏽‍♀️🔥

CodeClimb is a small interactive prototype that treats growth like a climb instead of a straight line.  
It tracks stamina, XP, and levels as you move through branching, real-life inspired scenarios.

Built to showcase:
- Game-informed systems thinking
- Front-end interaction design
- A playful, narrative-driven approach to learning and mindset

---

## 🎮 Experience Overview

### Summit View (Home)
The landing page introduces the metaphor:
- Growth isn’t linear
- You “ascend” into a track instead of just clicking through text
- Call-to-action takes you to **Base Camp**

### Base Camp – 3 Route Track
At Base Camp, you move through a 3-challenge sequence:

1. **Stuck on the Wall** – debugging, frustration, and coming back with strategy  
2. **Too Many Routes** – overwhelm, prioritization, and protecting your energy  
3. **Imposter Ridge** – being the learner in the room and choosing curiosity over shrinking  

Each choice updates:
- ⭐ **XP**
- 💪 **Stamina**
- 🗻 **Level** (with a level-up when XP passes a threshold)

This mirrors how players and developers build resilience over time: not from perfect choices, but from reflective ones.

---

## 🛠 Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, vanilla JavaScript
- **Concepts:** stateful UI, branching choices, lightweight game loop

---

## ▶️ Run Locally

From your terminal:

```bash
cd codeclimb         # or your project folder name
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

pip install -r requirements.txt

python app.py
