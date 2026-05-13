from flask import Flask, request, render_template
import model

app = Flask(__name__)

# load the data. v1 and v1.1 datafiles differ - 1.1 is the current online gnomad data
data = model.read_file('gnomad_constraint_1.1.csv')


@app.route('/')
def home():
    return render_template('index.html')
   

@app.route('/search', methods=['POST'])
def search():
    try:
        gene = request.form['gene']  # get the gene id from the input form
        
        if gene:
            selection = model.find_gene(gene, data)  #find the gene in the datafile
            output_text_1 ="Gene = {}".format(selection['gene'])
            output_text_2 = "Missense Z = {}, LOEUF = {}".format(selection['mis_z'], selection['loeuf'])
        return render_template('index.html', output_text_1 = output_text_1, output_text_2 = output_text_2)
    except Exception as e:
        return render_template('index.html', output_text_1=f'Error: {str(e)}')


if __name__ == '__main__':
    app.run()