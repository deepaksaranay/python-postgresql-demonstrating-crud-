# Assignment 7 - Database Operations with Python

## What I Did

In this assignment I learned how to connect Python to a PostgreSQL database and do basic operations like creating a table, inserting data, and reading it back.

I used the psycopg2 library for this. It lets Python talk to PostgreSQL.

---

## Steps I Followed

### 1. Created the database in PostgreSQL

I opened psql and ran:
```sql
CREATE DATABASE assignment_db;
```

### 2. Installed psycopg2

```bash
pip install psycopg2-binary
```

### 3. Wrote getConnection()

This function connects to the database. I need to give it the host, database name, username and password. If the password is wrong it will throw an error.

### 4. Wrote table()

This creates a students table with 4 columns - id, name, age and course. I used SERIAL for id so it auto-increments. I also used IF NOT EXISTS so it doesn't fail if I run it twice.

After every change to the database I had to call conn.commit() otherwise the changes don't actually save.

### 5. Wrote insert_data()

I made a list of 4 students and looped through them. I used %s placeholders instead of putting values directly in the string. My mentor said this is safer because of SQL injection.

### 6. Wrote retrieve_data()

I used fetchall() to get all rows at once and then printed them in a loop.

---

## What I Learned

- psycopg2.connect() needs the right credentials or it won't connect
- Every INSERT/UPDATE/DELETE needs conn.commit() to actually save
- Cursors are what actually execute the SQL, the connection just opens the door
- fetchall() returns a list of tuples, fetchone() returns just one row
- %s placeholders are safer than putting data directly in the SQL string

---

## How to Run

1. Make sure PostgreSQL is running
2. Create the database: `CREATE DATABASE assignment_db;`
3. Update the password in getConnection()
4. Run: `python database_operations.py`
