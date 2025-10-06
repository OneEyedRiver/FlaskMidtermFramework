from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, SubmitField,BooleanField, RadioField
app=Flask(__name__)
app.config['SECRET_KEY']='susi'


class quiz(FlaskForm):
    room= SelectField('Room', choices=[
        (1500.0, 'Single'),
        (2500.0, 'Deluxe'),
        (5000.0, 'Vip'),
        ])
    
    eb=BooleanField('Extra Bed')
    wifi=BooleanField('Wifi')

    
    cb=BooleanField('Complementary Breakfast')

    # discount= RadioField('Room', choices=[
    #     (0.1, 'PWD'),
    #     (0.2, 'Senior'),
    #     ])
    discount= RadioField('Room', choices=[
        ('pwd', 'PWD'),
        ('senior', 'Senior'),
        ])
    
    noDays= StringField('Number of Days')

    enter= SubmitField('Enter')
    total=StringField('Total Amount')
    


@app.route('/', methods=['POST', 'GET'])
def index():
    form= quiz()
    extras=0.0
    disc2=0.0
    if form.validate_on_submit():
        try:
         if form.eb.data:
            extras += 1000.0
         if form.wifi.data:
            extras += 300.0
         if form.cb.data:
            extras += 500.0
         initial=((float(form.room.data) + float(extras)) * float(form.noDays.data))
         match form.discount.data:
            case 'pwd':
               disc2=float(initial * 0.1)
            case 'senior':
               disc2=float(initial * 0.2)
            case _:
               disc2=0
              
        
        #  disc=((float(form.room.data) + float(extras)) * float(form.noDays.data)) * float(form.discount.data)
        #  initial=((float(form.room.data) + float(extras)) * float(form.noDays.data))- float(disc)
         totalz=float(initial - disc2)
         form.total.data= str(totalz)
        except(TypeError, ValueError):
           form.total.data='ERROR'
    return render_template('index.html', form=form)

