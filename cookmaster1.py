import sqlite3

# ---------------------- Database Setup ----------------------
def init_db():
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    # Create users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                name TEXT,
                email TEXT
            )''')
    # Create courses table
    c.execute('''CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                level TEXT,
                price INTEGER
            )''')
    conn.commit()
    conn.close()

# ---------------------- User Functions ----------------------
def register():
    username = input("Choose a username: ")
    password = input("Choose a password: ")  # visible password
    name = input("Your full name: ")
    email = input("Email: ")
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, password, name, email) VALUES (?, ?, ?, ?)",
                  (username, password, name, email))
        conn.commit()
        print("Registration successful!\n")
    except sqlite3.IntegrityError:
        print("Username already exists.\n")
    conn.close()

def login():
    username = input("Username: ")
    password = input("Password: ")  # visible password
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()
    if user:
        print(f"\nWelcome back, {user[3]}!\n")
        return user[0]  # return user_id
    else:
        print("\nLogin failed.\n")
        return None

def edit_profile(user_id):
    name = input("Update your name: ")
    email = input("Update your email: ")
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    c.execute("UPDATE users SET name=?, email=? WHERE id=?", (name, email, user_id))
    conn.commit()
    conn.close()
    print("Profile updated.\n")

# ---------------------- Course Functions ----------------------
def view_courses():
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    c.execute("SELECT * FROM courses")
    courses = c.fetchall()
    if courses:
        print("\n--- Available Courses ---")
        for course in courses:
            print(f"ID: {course[0]}, Title: {course[1]}, Level: {course[2]}, Price: ¥{course[3]}")
    else:
        print("\nNo courses available.")
    conn.close()

def add_course():
    title = input("Course Title: ")
    level = input("Course Level (Beginner/Intermediate/Advanced): ")
    price = int(input("Course Price (¥): "))
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    c.execute("INSERT INTO courses (title, level, price) VALUES (?, ?, ?)", (title, level, price))
    conn.commit()
    conn.close()
    print("Course added.\n")

def update_course():
    course_id = int(input("Enter course ID to update: "))
    title = input("New Title: ")
    level = input("New Level: ")
    price = int(input("New Price: "))
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    c.execute("UPDATE courses SET title=?, level=?, price=? WHERE id=?", (title, level, price, course_id))
    conn.commit()
    conn.close()
    print("Course updated.\n")

def delete_course():
    course_id = int(input("Enter course ID to delete: "))
    conn = sqlite3.connect("cookmaster.db")
    c = conn.cursor()
    c.execute("DELETE FROM courses WHERE id=?", (course_id,))
    conn.commit()
    conn.close()
    print("Course deleted.\n")

# ---------------------- Main Menu ----------------------
def main():
    init_db()
    print("Welcome to CookMaster Course Management System")
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            register()
        elif choice == "2":
            user_id = login()
            if user_id:
                while True:
                    print("\n1. View Courses\n2. Add Course\n3. Update Course\n4. Delete Course\n5. Edit Profile\n6. Logout")
                    inner_choice = input("Select an action: ")
                    if inner_choice == "1":
                        view_courses()
                    elif inner_choice == "2":
                        add_course()
                    elif inner_choice == "3":
                        update_course()
                    elif inner_choice == "4":
                        delete_course()
                    elif inner_choice == "5":
                        edit_profile(user_id)
                    elif inner_choice == "6":
                        break
                    else:
                        print("Invalid option.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()
