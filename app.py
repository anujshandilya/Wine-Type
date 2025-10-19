from flask import Flask, render_template, request
from utils import utils, logger
import pandas as pd
import pickle

app = Flask(__name__)

# logger = logger(app)

@app.route('/', methods = ['GET'])
def home():
    app.logger.info("Started to run index.html.")
    return render_template('index.html')


@app.route('/predict', methods = ['POST'])
def pred():

    app.logger.info("Entered into predict func.\nNow Data is fetched from form")
    data = request.form

    app.logger.info("Data is going to clean from utils.")
    df = utils.clean_data(data)

    app.logger.info("Model is loading.")
    model = pickle.load(open('Notebook/Model.pkl', 'rb'))

    app.logger.info("Predicting using model")
    y_pred = model.predict(df)

    app.logger.info("Changing the name")
    prediction = utils.tell_name(y_pred)

    app.logger.info("Rendering on webpage to show the result.")
    return render_template('pred.html', prediction = prediction)

if __name__ == '__main__':
    # app = create_app()
    app.run(debug=True)