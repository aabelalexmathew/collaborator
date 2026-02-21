# The Collaborator 🤝

**The Collaborator** is a web-based search tool designed to find the shortest path between developers across different tech ecosystems. Using a **Breadth-First Search (BFS)** algorithm, the app traverses a network of developers and projects to find how two people are connected—whether through AI, Systems programming, or Web development.

## 🚀 Features
* **Degree of Separation:** Calculates the shortest connection path between any two developers in the dataset.
* **Dynamic Search:** Integrated with `Choices.js` for a fast, dark-themed searchable dropdown interface.
* **Cross-Industry Data:** A custom-bridged dataset connecting industry giants like Sam Altman (AI) to pioneers like Grace Hopper (Systems) and modern devs like Ryan Florence (Web).
* **Responsive UI:** A sleek, dark-mode interface built with Flask and custom CSS.

## 🛠️ Tech Stack
* **Backend:** Python / Flask
* **Frontend:** HTML5, CSS3, JavaScript 
* **Algorithm:** Breadth-First Search (BFS)
* **Data:** CSV-based relational datasets (Developers, Projects, Contributions)

## 🔒 Academic Integrity
To comply with academic security policies, the core logic files (`degree.py` and `util.py`) have been excluded from this public repository using `.gitignore`. The focus of this repository is on the **Frontend implementation, UI/UX design, and Data Architecture.**

## 📸 Preview
<img width="1352" height="593" alt="Screenshot 2026-02-22 010232" src="https://github.com/user-attachments/assets/c6246508-30f1-428d-957b-5bcdad2cd187" />
<img width="1349" height="593" alt="Screenshot 2026-02-22 010302" src="https://github.com/user-attachments/assets/8f919dcb-afdf-4074-90bc-f5c6f0e5a379" />


## ⚙️ Setup
To run this project locally:
1. Clone the repository.
2. Ensure you have your own BFS logic implementation in the `logic/` folder.
3. Run `python app.py`.
4. Open `http://127.0.0.1:5000` in your browser.
