# Travel Recommendation System

A menu-driven **Class 12 Python + MySQL** project that recommends Indian travel destinations based on user preferences (travel date/season, trip duration, travel companion type, and preferred destination category). It also performs SQL & Pandas data analysis and generates Matplotlib visualizations.

---

## Features

* **Automatic Database Setup:** Creates the `travel_recommendation` database, sets up the `destinations` table, and automatically populates **100 unique Indian destinations** on the first run.
* **Smart Recommendation Engine:**
  * Automatically detects the season (`Summer`, `Monsoon`, or `Winter`) from the user's travel date.
  * Scores destinations out of **100%** based on:
    * **Best Season Match:** +30 points
    * **Destination Type Match:** +30 points
    * **Travel Type Match** (`Solo`, `Family`, `Friends`): +20 points
    * **Trip Duration Fit** (`min_days` to `max_days`): +20 points
  * Displays the **Top 3** recommended destinations.
* **Database Browsing & Search:** View all 100 destinations sorted alphabetically or search by partial destination name.
* **SQL & Pandas Data Analysis:** Displays destination breakdowns by category, season, top 10 states, and average recommended trip lengths using SQL (`GROUP BY`, `COUNT`, `AVG`) and Pandas DataFrames.
* **Data Visualization (Matplotlib):** Generates and optionally saves PNG charts for:
  1. Destination Type Distribution (Bar Chart)
  2. Best Season Distribution (Pie Chart)
  3. State-wise Destination Count (Horizontal Bar Chart)
  4. Top 3 Travel Recommendation Match Scores (Bar Chart)

---

## Tech Stack

* **Language:** Python 3
* **Database:** MySQL
* **Libraries:**
  * `mysql-connector-python` (MySQL connectivity)
  * `pandas` (Data manipulation & analysis)
  * `matplotlib` (Data visualization)
  * `datetime` (Built-in module for date/season parsing)

---

## Prerequisites & Installation

1. **Install Python 3** and **MySQL Server** on your system.
2. **Install the required Python libraries** via terminal/command prompt:
   ```bash
   pip install mysql-connector-python pandas matplotlib
   ```

---

## Configuration & How to Run

1. Open the Python script and locate **Section 2 (MYSQL CONNECTION)**:
   ```python
   host = "localhost"
   user = "root"
   password = "your_password_here"  # <-- Replace with your MySQL password
   database = "travel_recommendation"
   ```
2. Update `password` (and `user` if different) with your local MySQL credentials.
3. Make sure your MySQL server is running.
4. Run the script:
   ```bash
   python travel_recommendation.py
   ```

---

## Database Schema

**Table:** `destinations`

| Column | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `INT` | `PRIMARY KEY`, `AUTO_INCREMENT` | Unique destination ID |
| `destination` | `VARCHAR(60)` | `NOT NULL`, `UNIQUE` | Name of the place |
| `state` | `VARCHAR(40)` | `NOT NULL` | State or Union Territory |
| `type` | `VARCHAR(20)` | `NOT NULL` | Category (`Hill`, `Beach`, `Historical`, `Wildlife`, `Religious`, `Adventure`, `Nature`) |
| `best_season` | `VARCHAR(10)` | `NOT NULL` | Ideal season (`Summer`, `Monsoon`, `Winter`) |
| `travel_type` | `VARCHAR(10)` | `NOT NULL` | Ideal group (`Family` or `Friends`) |
| `min_days` | `INT` | `NOT NULL` | Minimum recommended trip days |
| `max_days` | `INT` | `NOT NULL` | Maximum recommended trip days |

---

## Menu Options

```text
==================================================
           TRAVEL RECOMMENDATION SYSTEM
==================================================

1. Find Travel Recommendations
2. View All Destinations
3. Search Destinations
4. View Travel Statistics
5. Generate Graphs
6. Exit
```
