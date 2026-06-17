# 🧠 TriviaEngine

A robust, object-oriented desktop quiz application built with Python, Tkinter, and the Open Trivia Database (OpenTDB) API. 

This codebase prioritizes clean **Object-Oriented Programming (OOP)** architectures, strict separation of concerns, defensive asset management, and modular namespace isolation.

---

## ⚡ Architectural Highlights

* **True Separation of Concerns:** Logic is completely isolated across distinct tiers—data mapping (`Question`), core business logic (`TriviaBrain`), and event-driven rendering (`QuizInterface`).
* **Dependency Injection:** The User Interface does not instantiate its own logical core; instead, a configured `TriviaBrain` instance is cleanly injected into the interface lifecycle on initialization.
* **Defensive Resource Loading:** Built-in fault tolerance gracefully handles environment discrepancies by automatically falling back to native text components if custom button images (`true.png`/`false.png`) are missing or corrupted.
* **Asynchronous-Style UI Timers:** State feedback mechanics (canvas flashing green/red) are governed via Tkinter's internal execution clock loop (`.after()` and `.after_cancel()`) to prevent thread-locking UI freeze bugs.
* **Zero Import Side-Effects:** The orchestrator utilizes a guarded execution block (`if __name__ == "__main__":`), meaning every underlying component file can be safely imported as a module elsewhere without accidentally launching interfaces or parsing data prematurely.

---

## 📂 Repository File Blueprint

The application is engineered into the following modular layout:

| File Name               | Component Layer            | Core Responsibility                                                                                                                                    |
|:------------------------|:---------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **`main.py`**           | Main Orchestrator          | Operates behind a `__main__` entry guard; loops through raw data to build object arrays, stitches dependencies, and initializes the application loop.  |
| **`trivia_ui.py`**      | `QuizInterface` (View)     | Renders the Tkinter frame layout, captures user input clicks, handles responsive fallback configurations, and manages canvas color-flash reward loops. |
| **`trivia_brain.py`**   | `TriviaBrain` (Controller) | Tracks game score metrics, manages index advancements, decodes unescaped HTML characters, and assesses question accuracy.                              |
| **`question_model.py`** | `Question` (Model)         | Lightweight data-model blueprint defining text and answer properties.                                                                                  |
| **`trivia_data.py`**    | Data Acquisition Layer     | Handles network synchronization using the `requests` library to fetch and output live JSON payloads from the external API.                             |

---

## 🚀 Getting Started

### Prerequisites
* Python 3.8+
* `requests` library

### Installation & Execution
1. Clone this repository to your local system:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/TriviaEngine.git](https://github.com/YOUR_USERNAME/TriviaEngine.git)
   cd TriviaEngine
   
2. Install network dependencies:
   ```bash
   pip install requests

## 📈 Future Feature Roadmap

* **UI Configuration Panel:** Add a configuration panel to let users choose unique quiz categories, quantities, and difficulty tiers directly from the UI.
* **Persistent Storage:** Incorporate a persistent storage system (like an SQLite database file) to maintain a local leaderboard profile.
* **API Wrapper Abstraction:** Abstract the raw `requests` block in `trivia_data.py` into an error-handled API wrapper class to eliminate loose global logic entirely.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
