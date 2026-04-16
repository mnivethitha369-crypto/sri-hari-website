from flask import Flask, render_template
from dotenv import load_dotenv
import mysql.connector
import os

app = Flask(__name__)
load_dotenv()



# ✅ Add this function definition!
def get_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        port=int(os.environ.get("DB_PORT")),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME")
    )

# ================= Main Pages =================
@app.route("/")
def home():
   return render_template("index.html")

@app.route("/about")
def about():
    return render_template("About_us_page.html")

@app.route("/services")
def services():
    return render_template("services_page.html")

@app.route("/projects")
def projects():
    return render_template("projects_page.html")

@app.route("/achievements")
def achievements():
    return render_template("acheivements.html")

@app.route("/infrastructure")
def infrastructure():
    return render_template("infrastructure_page.html")

@app.route("/dealership")
def dealership():
    return render_template("dealership_page.html")
#FCECD6
@app.route("/contact")
def contact():
    return render_template("contact_page.html")

# ================= Sub-Pages =================
@app.route("/contact-form")
def contact_form():
    return render_template("contact.html")

@app.route("/dealership-detail")
def dealership_detail():
    return render_template("dealership.html")

@app.route("/infra")
def infra():
    return render_template("infra.html")

@app.route("/viewmore")
def viewmore():
    return render_template("viewmore.html")

# ================= DIAGNOSTIC ROUTE =================
@app.route("/check-tables")
def check_tables():
    conn = get_connection()
    cursor = conn.cursor()
    result = "<h2 style='font-family:monospace'>Table Diagnostics</h2>"

    tables = [
        "executive_dashboard",
        "skilled_workforce_dashboard",
        "operations_dashboard",
        "customer_dashboard"
    ]

    for table in tables:
        try:
            cursor.execute(f"DESCRIBE {table}")
            cols = cursor.fetchall()
            cursor.execute(f"SELECT * FROM {table} LIMIT 1")
            row = cursor.fetchone()
            result += f"<h3 style='color:green;font-family:monospace'>✅ {table}</h3>"
            result += "<pre>Columns: " + str([c[0] for c in cols]) + "</pre>"
            result += f"<pre>Column count: {len(row) if row else 0}</pre>"
            result += f"<pre>Data row: {row}</pre><hr>"
        except Exception as e:
            result += f"<h3 style='color:red;font-family:monospace'>❌ {table} — ERROR: {e}</h3><hr>"

    conn.close()
    return result

@app.route("/pages/<page_name>")
def pages(page_name):
    return render_template(f"pages/{page_name}.html")

# ================= Executive =================
@app.route("/executive")
def executive():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM executive_dashboard")
    data = cursor.fetchone()
    conn.close()

    if not data or len(data) < 4:
        return (f"<h2 style='font-family:monospace;color:red'>Error in executive_dashboard</h2>"
                f"<p>Table has {len(data) if data else 0} column(s). Need exactly 4 columns in order: "
                f"<b>revenue, profit, growth, projects</b></p>"
                f"<p>Run this SQL to fix:<br><code>ALTER TABLE executive_dashboard ADD COLUMN ... </code></p>"
                f"<p><a href='/check-tables'>→ Check all tables</a></p>")

    return render_template("executive.html",
        revenue=data[0],
        profit=data[1],
        growth=data[2],
        projects=data[3]
    )

# ================= Workforce =================
@app.route("/workforce")
def workforce():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM skilled_workforce_dashboard")
    data = cursor.fetchone()
    conn.close()

    if not data or len(data) < 4:
        return (f"<h2 style='font-family:monospace;color:red'>Error in skilled_workforce_dashboard</h2>"
                f"<p>Table has {len(data) if data else 0} column(s). Need exactly 4 columns in order: "
                f"<b>employees, safety, hours, labour</b></p>"
                f"<p><a href='/check-tables'>→ Check all tables</a></p>")

    return render_template("workforce.html",
        employees=data[0],
        safety=data[1],
        hours=data[2],
        labour=data[3]
    )

# ================= Operations =================
@app.route("/operations")
def operations():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM operations_dashboard")
    data = cursor.fetchone()
    conn.close()

    if not data or len(data) < 4:
        return (f"<h2 style='font-family:monospace;color:red'>Error in operations_dashboard</h2>"
                f"<p>Table has {len(data) if data else 0} column(s). Need exactly 4 columns in order: "
                f"<b>inventory, cost, efficiency, delivery</b></p>"
                f"<p><a href='/check-tables'>→ Check all tables</a></p>")

    return render_template("operations.html",
        inventory=data[0],
        cost=data[1],
        efficiency=data[2],
        delivery=data[3]
    )

# ================= Customer =================
@app.route("/customer")
def customer():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customer_dashboard")
    data = cursor.fetchone()
    conn.close()

    if not data or len(data) < 3:
        return (f"<h2 style='font-family:monospace;color:red'>Error in customer_dashboard</h2>"
                f"<p>Table has {len(data) if data else 0} column(s). Need exactly 3 columns in order: "
                f"<b>csat, response, support_cost</b></p>"
                f"<p><a href='/check-tables'>→ Check all tables</a></p>")

    return render_template("customer.html",
        csat=data[0],
        response=data[1],
        support_cost=data[2]
    )

if __name__ == "__main__":
    app.run(debug=True)