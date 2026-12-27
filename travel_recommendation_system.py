# ============================================================
#              TRAVEL RECOMMENDATION SYSTEM
#              Class 12 Python + MySQL Project
# ============================================================
# SECTIONS IN THIS FILE
#   1. IMPORTS
#   2. MYSQL CONNECTION SETTINGS AND CONNECTION FUNCTIONS
#   3. DATABASE AND TABLE CREATION
#   4. INITIAL DATA (100 DESTINATIONS) AND INSERTION
#   5. USER INPUT
#   6. RECOMMENDATION LOGIC
#   7. PANDAS DATA ANALYSIS + SQL QUERIES
#   8. MATPLOTLIB VISUALIZATION + SAVE GRAPH
#   9. MAIN MENU
# ============================================================


# ============================================================
# 1. IMPORTS
# ============================================================
from datetime import datetime          # to read the travel date and find the season
import mysql.connector                 # to connect Python with MySQL
from mysql.connector import Error      # to catch MySQL errors
import pandas as pd                    # for DataFrames and data analysis
import matplotlib.pyplot as plt        # for drawing graphs


# ============================================================
# 2. MYSQL CONNECTION
# ------------------------------------------------------------
# >>> CHANGE THESE VALUES TO YOUR OWN MYSQL DETAILS <<<
# ============================================================
host = "localhost"
user = "root"
password = "your_password_here"        # <-- type your MySQL password here
database = "travel_recommendation"


def connect_server():
    """Connect to the MySQL server (without choosing a database yet)."""
    return mysql.connector.connect(host=host, user=user, password=password)


def connect_database():
    """Connect to our 'travel_recommendation' database."""
    return mysql.connector.connect(
        host=host, user=user, password=password, database=database
    )


# ============================================================
# 3. DATABASE AND TABLE CREATION
# ============================================================
def create_database():
    """Create the database if it does not already exist."""
    server = connect_server()
    cursor = server.cursor()
    try:
        cursor.execute("CREATE DATABASE IF NOT EXISTS travel_recommendation")
    finally:
        cursor.close()
        server.close()


def create_table(conn):
    """Create the 'destinations' table if it does not already exist."""
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS destinations (
                id          INT AUTO_INCREMENT PRIMARY KEY,
                destination VARCHAR(60) NOT NULL UNIQUE,
                state       VARCHAR(40) NOT NULL,
                type        VARCHAR(20) NOT NULL,
                best_season VARCHAR(10) NOT NULL,
                travel_type VARCHAR(10) NOT NULL,
                min_days    INT NOT NULL,
                max_days    INT NOT NULL
            )
        """)
        conn.commit()
    finally:
        cursor.close()


# ============================================================
# 4. INITIAL DATA (100 DESTINATIONS) AND INSERTION
# ------------------------------------------------------------
# Each tuple = (destination, state, type, best_season,
#               travel_type, min_days, max_days)
# ============================================================
DESTINATIONS = [
    ("Manali", "Himachal Pradesh", "Hill", "Winter", "Friends", 4, 7),
    ("Shimla", "Himachal Pradesh", "Hill", "Winter", "Family", 3, 5),
    ("Mussoorie", "Uttarakhand", "Hill", "Summer", "Family", 3, 5),
    ("Nainital", "Uttarakhand", "Hill", "Summer", "Family", 2, 4),
    ("Rishikesh", "Uttarakhand", "Adventure", "Winter", "Friends", 2, 4),
    ("Auli", "Uttarakhand", "Adventure", "Winter", "Friends", 3, 5),
    ("Jim Corbett", "Uttarakhand", "Wildlife", "Winter", "Family", 2, 3),
    ("Leh", "Ladakh", "Adventure", "Summer", "Friends", 5, 8),
    ("Srinagar", "Jammu & Kashmir", "Hill", "Summer", "Family", 4, 7),
    ("Gulmarg", "Jammu & Kashmir", "Hill", "Winter", "Friends", 3, 5),
    ("Pahalgam", "Jammu & Kashmir", "Hill", "Summer", "Family", 3, 5),
    ("Dharamshala", "Himachal Pradesh", "Hill", "Summer", "Friends", 3, 5),
    ("Dalhousie", "Himachal Pradesh", "Hill", "Summer", "Family", 3, 5),
    ("Kasol", "Himachal Pradesh", "Adventure", "Summer", "Friends", 3, 5),
    ("Spiti Valley", "Himachal Pradesh", "Adventure", "Summer", "Friends", 5, 8),
    ("Kasauli", "Himachal Pradesh", "Hill", "Summer", "Family", 2, 4),
    ("Goa", "Goa", "Beach", "Winter", "Friends", 3, 6),
    ("Gokarna", "Karnataka", "Beach", "Winter", "Friends", 3, 5),
    ("Andaman Islands", "Andaman & Nicobar Islands", "Beach", "Winter", "Family", 5, 7),
    ("Lakshadweep", "Lakshadweep", "Beach", "Winter", "Family", 4, 6),
    ("Munnar", "Kerala", "Hill", "Winter", "Family", 3, 5),
    ("Alleppey", "Kerala", "Nature", "Winter", "Family", 2, 4),
    ("Wayanad", "Kerala", "Wildlife", "Winter", "Friends", 3, 5),
    ("Thekkady", "Kerala", "Wildlife", "Winter", "Family", 2, 4),
    ("Ooty", "Tamil Nadu", "Hill", "Summer", "Family", 3, 5),
    ("Kodaikanal", "Tamil Nadu", "Hill", "Summer", "Friends", 3, 5),
    ("Coorg", "Karnataka", "Hill", "Winter", "Friends", 3, 5),
    ("Chikmagalur", "Karnataka", "Hill", "Winter", "Friends", 2, 4),
    ("Mysuru", "Karnataka", "Historical", "Winter", "Family", 2, 3),
    ("Hampi", "Karnataka", "Historical", "Winter", "Friends", 2, 4),
    ("Jaipur", "Rajasthan", "Historical", "Winter", "Family", 2, 4),
    ("Udaipur", "Rajasthan", "Historical", "Winter", "Family", 2, 4),
    ("Jaisalmer", "Rajasthan", "Adventure", "Winter", "Friends", 2, 4),
    ("Jodhpur", "Rajasthan", "Historical", "Winter", "Family", 2, 3),
    ("Mount Abu", "Rajasthan", "Hill", "Summer", "Family", 2, 4),
    ("Pushkar", "Rajasthan", "Religious", "Winter", "Friends", 1, 3),
    ("Agra", "Uttar Pradesh", "Historical", "Winter", "Family", 1, 2),
    ("Varanasi", "Uttar Pradesh", "Religious", "Winter", "Family", 2, 4),
    ("Lucknow", "Uttar Pradesh", "Historical", "Winter", "Family", 2, 3),
    ("Mathura", "Uttar Pradesh", "Religious", "Winter", "Family", 1, 2),
    ("Ayodhya", "Uttar Pradesh", "Religious", "Winter", "Family", 1, 3),
    ("Khajuraho", "Madhya Pradesh", "Historical", "Winter", "Family", 1, 3),
    ("Ujjain", "Madhya Pradesh", "Religious", "Winter", "Family", 1, 3),
    ("Pachmarhi", "Madhya Pradesh", "Hill", "Summer", "Family", 2, 4),
    ("Kanha National Park", "Madhya Pradesh", "Wildlife", "Winter", "Family", 2, 4),
    ("Bandhavgarh", "Madhya Pradesh", "Wildlife", "Winter", "Friends", 2, 4),
    ("Rann of Kutch", "Gujarat", "Adventure", "Winter", "Friends", 2, 4),
    ("Ahmedabad", "Gujarat", "Historical", "Winter", "Family", 2, 3),
    ("Gir National Park", "Gujarat", "Wildlife", "Winter", "Family", 2, 4),
    ("Somnath", "Gujarat", "Religious", "Winter", "Family", 1, 3),
    ("Dwarka", "Gujarat", "Religious", "Winter", "Family", 2, 3),
    ("Mumbai", "Maharashtra", "Historical", "Winter", "Friends", 2, 4),
    ("Pune", "Maharashtra", "Historical", "Winter", "Friends", 2, 3),
    ("Lonavala", "Maharashtra", "Hill", "Monsoon", "Friends", 2, 3),
    ("Mahabaleshwar", "Maharashtra", "Hill", "Monsoon", "Family", 2, 4),
    ("Ajanta Caves", "Maharashtra", "Historical", "Winter", "Family", 1, 2),
    ("Ellora Caves", "Maharashtra", "Historical", "Winter", "Family", 1, 2),
    ("Nashik", "Maharashtra", "Religious", "Winter", "Family", 2, 3),
    ("Amritsar", "Punjab", "Historical", "Winter", "Family", 2, 3),
    ("Chandigarh", "Chandigarh", "Historical", "Winter", "Family", 2, 3),
    ("Delhi", "Delhi", "Historical", "Winter", "Family", 2, 4),
    ("Haridwar", "Uttarakhand", "Religious", "Winter", "Family", 1, 3),
    ("Bodh Gaya", "Bihar", "Religious", "Winter", "Family", 1, 3),
    ("Patna", "Bihar", "Historical", "Winter", "Family", 2, 3),
    ("Kolkata", "West Bengal", "Historical", "Winter", "Friends", 2, 4),
    ("Darjeeling", "West Bengal", "Hill", "Summer", "Family", 3, 5),
    ("Kalimpong", "West Bengal", "Hill", "Summer", "Friends", 2, 4),
    ("Sundarbans", "West Bengal", "Wildlife", "Winter", "Friends", 2, 4),
    ("Gangtok", "Sikkim", "Hill", "Summer", "Friends", 3, 5),
    ("Pelling", "Sikkim", "Hill", "Summer", "Family", 3, 5),
    ("Shillong", "Meghalaya", "Hill", "Summer", "Friends", 3, 5),
    ("Cherrapunji", "Meghalaya", "Nature", "Monsoon", "Friends", 2, 4),
    ("Kaziranga National Park", "Assam", "Wildlife", "Winter", "Family", 2, 4),
    ("Guwahati", "Assam", "Religious", "Winter", "Family", 2, 3),
    ("Tawang", "Arunachal Pradesh", "Hill", "Summer", "Friends", 4, 7),
    ("Ziro Valley", "Arunachal Pradesh", "Nature", "Summer", "Friends", 3, 5),
    ("Puri", "Odisha", "Beach", "Winter", "Family", 2, 4),
    ("Bhubaneswar", "Odisha", "Historical", "Winter", "Family", 2, 3),
    ("Konark", "Odisha", "Historical", "Winter", "Family", 1, 2),
    ("Hyderabad", "Telangana", "Historical", "Winter", "Friends", 2, 4),
    ("Warangal", "Telangana", "Historical", "Winter", "Family", 1, 2),
    ("Visakhapatnam", "Andhra Pradesh", "Beach", "Winter", "Family", 2, 4),
    ("Araku Valley", "Andhra Pradesh", "Hill", "Winter", "Friends", 2, 4),
    ("Pondicherry", "Puducherry", "Beach", "Winter", "Friends", 2, 4),
    ("Mahabalipuram", "Tamil Nadu", "Historical", "Winter", "Family", 1, 2),
    ("Madurai", "Tamil Nadu", "Religious", "Winter", "Family", 2, 3),
    ("Rameswaram", "Tamil Nadu", "Religious", "Winter", "Family", 2, 3),
    ("Kanyakumari", "Tamil Nadu", "Beach", "Winter", "Family", 2, 3),
    ("Bengaluru", "Karnataka", "Historical", "Winter", "Friends", 2, 3),
    ("Tirupati", "Andhra Pradesh", "Religious", "Winter", "Family", 1, 2),
    ("Diu", "Daman & Diu", "Beach", "Winter", "Friends", 2, 3),
    ("Chittorgarh", "Rajasthan", "Historical", "Winter", "Family", 1, 2),
    ("Ranthambore", "Rajasthan", "Wildlife", "Winter", "Friends", 2, 4),
    ("Varkala", "Kerala", "Beach", "Winter", "Friends", 2, 4),
    # --- Replacements / additions to keep exactly 100 UNIQUE destinations ---
    # ("Alappuzha" in the given list is the same place as "Alleppey",
    #  so it was replaced; 5 more were added to reach 100.)
    ("Kochi", "Kerala", "Historical", "Winter", "Family", 2, 3),
    ("Bikaner", "Rajasthan", "Historical", "Winter", "Family", 1, 3),
    ("Orchha", "Madhya Pradesh", "Historical", "Winter", "Family", 1, 2),
    ("Valley of Flowers", "Uttarakhand", "Nature", "Monsoon", "Friends", 4, 6),
    ("Majuli", "Assam", "Nature", "Winter", "Friends", 2, 4),
    ("Kovalam", "Kerala", "Beach", "Winter", "Family", 2, 4),
]


def insert_initial_data(conn):
    """Insert the 100 destinations ONLY if the table is empty."""
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT COUNT(*) FROM destinations")
        total = cursor.fetchone()[0]

        if total > 0:
            # Table already has data, so we do not insert again.
            return

        query = """
            INSERT INTO destinations
            (destination, state, type, best_season, travel_type, min_days, max_days)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        cursor.executemany(query, DESTINATIONS)   # inserts all rows together
        conn.commit()
        print(f"{cursor.rowcount} destinations added to the database.")
    finally:
        cursor.close()


# ============================================================
# 5. USER INPUT
# ============================================================
SEASON_NAMES = ["Summer", "Monsoon", "Winter"]
TRAVEL_TYPES = {1: "Solo", 2: "Family", 3: "Friends"}
DEST_TYPES = {1: "Hill", 2: "Beach", 3: "Historical", 4: "Wildlife",
              5: "Religious", 6: "Adventure", 7: "Nature"}


def determine_season(month):
    """March-May = Summer, June-September = Monsoon, October-February = Winter."""
    if 3 <= month <= 5:
        return "Summer"
    elif 6 <= month <= 9:
        return "Monsoon"
    else:
        return "Winter"


def ask_choice(title, options):
    """Show a numbered list and keep asking until a valid number is chosen."""
    print(f"\n{title}")
    for number, name in options.items():
        print(f"{number}. {name}")
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice in options:
                return options[choice]
        except ValueError:
            pass
        print("Invalid input. Please enter a valid option.")


def get_user_preferences():
    """Collect all details needed for the recommendation."""
    print("\n--- Enter Your Travel Details ---")

    # A. Travel date -> season
    while True:
        date_text = input("\nEnter your travel date (DD-MM-YYYY): ").strip()
        try:
            travel_date = datetime.strptime(date_text, "%d-%m-%Y")
            break
        except ValueError:
            print("Invalid date. Please use the format DD-MM-YYYY (e.g. 15-12-2026).")
    season = determine_season(travel_date.month)
    print(f"Travel Date: {date_text}")
    print(f"Detected Season: {season}")

    # B. Travel type
    travel_type = ask_choice("Select travel type:", TRAVEL_TYPES)

    # C. Trip duration
    while True:
        try:
            days = int(input("\nEnter trip duration in days: "))
            if days > 0:
                break
            print("Duration must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number like 4.")

    # D. Preferred destination type
    dest_type = ask_choice("Select preferred destination type:", DEST_TYPES)

    # E. Current location (just text, no maps or APIs)
    location = input("\nEnter your current location: ").strip()
    if location == "":
        location = "Not given"

    return {"date": date_text, "season": season, "travel_type": travel_type,
            "days": days, "dest_type": dest_type, "location": location}


# ============================================================
# 7 (part). LOADING DATA FROM MYSQL INTO PANDAS
# (placed here because the recommendation logic needs it)
# ============================================================
COLUMNS = ["id", "destination", "state", "type", "best_season",
           "travel_type", "min_days", "max_days"]


def load_dataframe(conn, query="SELECT * FROM destinations", params=None):
    """Run a SELECT query and return the result as a Pandas DataFrame."""
    cursor = conn.cursor()
    try:
        cursor.execute(query, params or ())
        rows = cursor.fetchall()
        names = [col[0] for col in cursor.description]
        return pd.DataFrame(rows, columns=names)
    finally:
        cursor.close()


# ============================================================
# 6. RECOMMENDATION LOGIC
# ------------------------------------------------------------
# Score = Season 30 + Type 30 + Travel type 20 + Duration 20 = 100
# ============================================================
def get_recommendations(conn, prefs):
    """Return a DataFrame with the Top 3 destinations (highest score first)."""
    # Solo travellers are matched with 'Friends' style destinations
    # because our dataset only has 'Family' and 'Friends' categories.
    wanted_group = "Friends" if prefs["travel_type"] == "Solo" else prefs["travel_type"]

    # STEP 1 (SQL): fetch only destinations that match at least one preference.
    query = """
        SELECT * FROM destinations
        WHERE best_season = %s
           OR type = %s
           OR travel_type = %s
           OR (min_days <= %s AND max_days >= %s)
    """
    params = (prefs["season"], prefs["dest_type"], wanted_group,
              prefs["days"], prefs["days"])
    df = load_dataframe(conn, query, params)

    if df.empty:
        return df

    # STEP 2 (Pandas): calculate the score for every row.
    df["score"] = 0
    df.loc[df["best_season"] == prefs["season"], "score"] += 30
    df.loc[df["type"] == prefs["dest_type"], "score"] += 30
    df.loc[df["travel_type"] == wanted_group, "score"] += 20
    in_range = (df["min_days"] <= prefs["days"]) & (prefs["days"] <= df["max_days"])
    df.loc[in_range, "score"] += 20

    # STEP 3 (Pandas): sort by score (high to low), then by name, take top 3.
    df = df.sort_values(by=["score", "destination"], ascending=[False, True])
    return df.head(3).reset_index(drop=True)


def show_recommendations(top3, prefs):
    """Print the Top 3 recommendations nicely."""
    print("\n" + "=" * 50)
    print("TOP 3 RECOMMENDATIONS".center(50))
    print("=" * 50)
    print(f"Your Location : {prefs['location']}")
    print(f"Season        : {prefs['season']}   |   Trip: {prefs['days']} day(s)")
    print(f"Travel Type   : {prefs['travel_type']}   |   Prefers: {prefs['dest_type']}")

    for position, row in top3.iterrows():
        print(f"\n{position + 1}. {row['destination']}")
        print(f"   State: {row['state']}")
        print(f"   Type: {row['type']}")
        print(f"   Best Season: {row['best_season']}")
        print(f"   Recommended Duration: {row['min_days']}-{row['max_days']} days")
        print(f"   Match Score: {row['score']}%")
        # Small use of the location text: check if user is already in that state.
        if prefs["location"].lower() in (row["state"].lower(), row["destination"].lower()):
            print("   Note: This is where you currently are!")


# ============================================================
# 7. PANDAS DATA ANALYSIS + SQL QUERIES
# ============================================================
def show_all_destinations(conn):
    """SQL: SELECT ... ORDER BY.  Pandas: display as a table."""
    df = load_dataframe(conn, "SELECT * FROM destinations ORDER BY destination ASC")
    if df.empty:
        print("\nThe destinations table is empty.")
        return
    print(f"\nAll Destinations ({len(df)} records)\n")
    print(df.to_string(index=False))


def search_destination(conn):
    """SQL: SELECT ... WHERE ... LIKE (partial name search)."""
    text = input("\nEnter destination name: ").strip()
    if text == "":
        print("Search text cannot be empty.")
        return
    query = "SELECT * FROM destinations WHERE destination LIKE %s ORDER BY destination"
    df = load_dataframe(conn, query, (f"%{text}%",))
    if df.empty:
        print(f"No destinations found for '{text}'.")
    else:
        print(f"\nResults for '{text}':\n")
        print(df.to_string(index=False))


def show_statistics(conn):
    """Several SQL queries (GROUP BY, COUNT, AVG) plus Pandas analysis."""
    # 1. COUNT + GROUP BY + ORDER BY: destinations by type
    q1 = """SELECT type, COUNT(*) AS total FROM destinations
            GROUP BY type ORDER BY total DESC"""
    print("\n--- Destinations by Type (GROUP BY, COUNT) ---")
    print(load_dataframe(conn, q1).to_string(index=False))

    # 2. COUNT + GROUP BY: destinations by season
    q2 = """SELECT best_season, COUNT(*) AS total FROM destinations
            GROUP BY best_season ORDER BY total DESC"""
    print("\n--- Destinations by Best Season ---")
    print(load_dataframe(conn, q2).to_string(index=False))

    # 3. COUNT + GROUP BY: top 10 states
    q3 = """SELECT state, COUNT(*) AS total FROM destinations
            GROUP BY state ORDER BY total DESC, state LIMIT 10"""
    print("\n--- Top 10 States by Number of Destinations ---")
    print(load_dataframe(conn, q3).to_string(index=False))

    # 4. AVG: average recommended trip length for each type
    q4 = """SELECT type,
                   ROUND(AVG(min_days), 1) AS avg_min_days,
                   ROUND(AVG(max_days), 1) AS avg_max_days
            FROM destinations GROUP BY type ORDER BY avg_max_days DESC"""
    print("\n--- Average Recommended Days by Type (AVG) ---")
    print(load_dataframe(conn, q4).to_string(index=False))

    # 5. WHERE with a parameter: Winter destinations
    q5 = "SELECT COUNT(*) AS winter_destinations FROM destinations WHERE best_season = %s"
    print("\n--- Destinations Best Visited in Winter (WHERE) ---")
    print(load_dataframe(conn, q5, ("Winter",)).to_string(index=False))

    # 6. Pandas analysis on the full DataFrame
    df = load_dataframe(conn)
    if df.empty:
        return
    print("\n--- Pandas Analysis ---")
    print("Total destinations:", len(df))
    print("Most common type  :", df["type"].value_counts().idxmax())
    print("Travel type split :")
    print(df["travel_type"].value_counts().to_string())
    print("Average trip length (max days) by season:")
    print(df.groupby("best_season")["max_days"].mean().round(1).to_string())


# ============================================================
# 8. MATPLOTLIB VISUALIZATION + SAVE GRAPH
# ============================================================
def save_graph(fig, filename):
    """Save the figure as a PNG image file."""
    try:
        fig.savefig(filename, dpi=150, bbox_inches="tight")
        print(f"\nGraph saved successfully as:\n{filename}")
    except Exception as error:
        print(f"Could not save the graph: {error}")


def show_and_offer_save(fig, filename):
    """Display the graph, then ask the user whether to save it."""
    plt.show()
    answer = input("Do you want to save this graph? (y/n): ").strip().lower()
    if answer == "y":
        save_graph(fig, filename)
    plt.close(fig)


def plot_destination_types(conn):
    """Graph 1: bar chart of destination types."""
    df = load_dataframe(conn)
    if df.empty:
        print("No data available to plot.")
        return
    counts = df["type"].value_counts()
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(counts.index, counts.values, color="teal")
    ax.set_title("Distribution of Travel Destinations by Type")
    ax.set_xlabel("Destination Type")
    ax.set_ylabel("Number of Destinations")
    for i, value in enumerate(counts.values):
        ax.text(i, value + 0.3, str(value), ha="center")
    show_and_offer_save(fig, "destination_type_distribution.png")


def plot_season_distribution(conn):
    """Graph 2: pie chart of best seasons."""
    df = load_dataframe(conn)
    if df.empty:
        print("No data available to plot.")
        return
    counts = df["best_season"].value_counts()
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90,
           colors=["#4da6ff", "#ffcc66", "#66cc99"])
    ax.set_title("Destinations by Best Season")
    show_and_offer_save(fig, "destinations_by_best_season.png")


def plot_state_distribution(conn):
    """Graph 3: horizontal bar chart of destinations per state/UT.
    A horizontal chart is used because there are many state names."""
    df = load_dataframe(conn)
    if df.empty:
        print("No data available to plot.")
        return
    counts = df["state"].value_counts().sort_values()   # smallest at bottom
    fig, ax = plt.subplots(figsize=(10, 9))
    ax.barh(counts.index, counts.values, color="orange")
    ax.set_title("Number of Destinations by State")
    ax.set_xlabel("Number of Destinations")
    ax.set_ylabel("State / UT")
    show_and_offer_save(fig, "destinations_by_state.png")


def plot_recommendation_scores(top3):
    """Graph 4: bar chart of the Top 3 match scores."""
    if top3 is None or top3.empty:
        print("\nNo recommendations yet. Please run option 1 first.")
        return
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(top3["destination"], top3["score"], color="green")
    ax.set_title("Top Travel Recommendations")
    ax.set_xlabel("Destination")
    ax.set_ylabel("Match Score")
    ax.set_ylim(0, 110)
    for i, value in enumerate(top3["score"]):
        ax.text(i, value + 2, str(value), ha="center")
    show_and_offer_save(fig, "top_travel_recommendations.png")


def graphs_menu(conn, top3):
    """Small sub-menu to choose a graph."""
    print("\n--- Generate Graphs ---")
    print("1. Destination Type Distribution (bar)")
    print("2. Best Season Distribution (pie)")
    print("3. State-wise Destination Count (bar)")
    print("4. Top Travel Recommendations (bar)")
    print("5. Back")
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        plot_destination_types(conn)
    elif choice == "2":
        plot_season_distribution(conn)
    elif choice == "3":
        plot_state_distribution(conn)
    elif choice == "4":
        plot_recommendation_scores(top3)
    elif choice == "5":
        return
    else:
        print("Invalid input. Please enter a valid option.")


# ============================================================
# 9. MAIN MENU
# ============================================================
def print_menu():
    print("\n" + "=" * 50)
    print("TRAVEL RECOMMENDATION SYSTEM".center(50))
    print("=" * 50)
    print("\n1. Find Travel Recommendations")
    print("2. View All Destinations")
    print("3. Search Destinations")
    print("4. View Travel Statistics")
    print("5. Generate Graphs")
    print("6. Exit")


def main():
    conn = None
    try:
        # Set up database, table and data
        create_database()
        conn = connect_database()
        create_table(conn)
        insert_initial_data(conn)
        print("Connected to MySQL database successfully.")
    except Error as error:
        print("\nMySQL connection failed:", error)
        print("Please check host, user and password in Section 2 and make sure")
        print("the MySQL server is running.")
        return

    top3 = None   # remembers the latest recommendations for Graph 4

    try:
        while True:
            print_menu()
            choice = input("\nEnter your choice: ").strip()
            try:
                if choice == "1":
                    prefs = get_user_preferences()
                    top3 = get_recommendations(conn, prefs)
                    if top3.empty:
                        print("\nNo matching destinations found.")
                    else:
                        show_recommendations(top3, prefs)
                        if input("\nShow recommendation graph? (y/n): ").strip().lower() == "y":
                            plot_recommendation_scores(top3)
                elif choice == "2":
                    show_all_destinations(conn)
                elif choice == "3":
                    search_destination(conn)
                elif choice == "4":
                    show_statistics(conn)
                elif choice == "5":
                    graphs_menu(conn, top3)
                elif choice == "6":
                    print("\nThank you for using the Travel Recommendation System. Goodbye!")
                    break
                else:
                    print("Invalid input. Please enter a valid option.")
            except Error as error:
                print("Database error:", error)
            except Exception as error:
                print("Something went wrong:", error)
    finally:
        # Always close the connection, even if an error happens.
        if conn is not None and conn.is_connected():
            conn.close()


if __name__ == "__main__":
    main()
