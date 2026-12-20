
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL
from flask import jsonify

# Create the Flask application(slide 100)
app = Flask(__name__)

# Configure the MySQL connection(slide 101)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = ''
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Initialize MySQL (slide 99)
mysql = MySQL()
mysql.init_app(app)


# Display the insertion form (slide 105)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Insert a new person into the database (slide 105)
@app.route('/addPerson', methods=['POST'])
def addPerson():

    # Retrieve data from the form(slide 132)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Connect to the database(slide 108)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Get the maximum existing ID
    cursor.execute("SELECT MAX(id) FROM person")
    result = cursor.fetchone()

    # Calculate the next ID
    max_id = result[0] if result[0] is not None else 0
    new_id = max_id + 1

    # Insert the new person(slide 108)
    cursor.execute(
        "INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_id, nom, prenom, points)
    )

    # Confirm the insertion(slide 108)
    conn.commit()

    # Close the connection(slide 108)   
    cursor.close()
    conn.close()

    # Return to the insertion form
    return redirect('/formAdd')

@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# Update an existing person (slide 105)
@app.route('/updatePerson', methods=['POST'])
def updatePerson():

    # Retrieve data from the form(slide 132)
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Connect to the database(slide 106)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Update the person (slide 106)
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )

    # Confirm the update (slide 108)
    conn.commit()

    # Close the connection(slide 108)
    cursor.close()
    conn.close()

    return redirect('/formUpdate')


@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Delete an existing person (slide 105)
@app.route('/deletePerson', methods=['POST'])
def deletePerson():

    # Retrieve the ID from the form(slide 132)
    id = request.form['valId']

    # Connect to the database(slide 108)    
    conn = mysql.connect()
    cursor = conn.cursor()

    # Delete the person
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    # Confirm the deletion (slide 108)
    conn.commit()

    # Close the connection(slide 108)
    cursor.close()
    conn.close()

    return redirect('/formDelete')
# Display all persons
@app.route('/')
def index():

    # Connect to the database(slide 108)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Select all persons
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()
    total_points = sum(person[3] for person in data)

    # Close the connection (slide 108)
    cursor.close()
    conn.close()
    return render_template('index.html', persons=data, total_points=total_points)

    

# Route to display the persons data in JSON format (slide 105)
@app.route('/dataJson')
def dataJson():
    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

# Run the Flask server(slide 90)
if __name__ == '__main__':
    app.run(debug=True, port=5000)
