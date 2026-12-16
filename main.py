# Import
from flask import Flask, render_template, request, send_from_directory


app = Flask(__name__)

# Form results
@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # ottenere l'immagine selezionata
        selected_image = request.form.get('image-selector')

        testo_sup = request.form['textTop']
        testo_inf = request.form['textBottom']
        colore_testo = request.form['color-selector']
        posizionamento_testo_superiore = request.form['textTop_y']
        posizionamento_testo_inferiore = request.form['textBottom_y']

        return render_template('index.html', 
                               selected_image=selected_image, 
                               selected_text_top=testo_sup,
                               selected_text_bottom=testo_inf,
                               selected_color=colore_testo,
                               selected_text_top_y=posizionamento_testo_superiore,
                               selected_text_bottom_y=posizionamento_testo_inferiore
                               )
    else:
        # Visualizzazione predefinita della prima immagine
        return render_template('index.html', selected_image='logo.svg')


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True)
