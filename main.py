from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    dekorace = {
        'svicky': False,
        'koule': False,
        'retezy': False,
    }

    if request.method == 'POST':
        dekorace['svicky'] = 'svíčky' in request.form
        dekorace['koule'] = 'koule' in request.form
        dekorace['retezy'] = 'řetěz' in request.form

    return render_template('xmas.html', dekorace=dekorace)



