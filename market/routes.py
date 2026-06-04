from market import app,db,bcrypt
from flask import render_template,request,redirect,session,url_for,flash
from market.models import Item,User
from market.form import Register_form,Login_form
from flask_login import login_required,login_user,logout_user,current_user
from market.utils import money_format

@app.route('/')
@app.route("/home")
@login_required
def home_page():
    budget=money_format(current_user.budget)
    return render_template('home.html',money=budget)


@app.route('/market',methods=['GET','POST'])
@login_required
def market_page():
    if request.method=='POST':
        if 'sell' in request.form:
            item_id=Item.query.filter_by(id=request.form['sell']).first()
            item_id.owner=None
            current_user.budget=item_id.price+current_user.budget
            db.session.commit()
            flash(f'Sucessfully Sell your {item_id.name} in Market',category='success')
        else:
            item_id=Item.query.filter_by(id=request.form['item_id']).first()
            item_price=item_id.price
            if current_user.budget>=item_price:
                current_user.budget=current_user.budget-item_price
                item_id.owner=current_user.id
                db.session.commit()
                flash(f'Sucessfully Purchase {item_id.name}',category='success')
            else:
                flash(f"Don't Have Enough Money to Purchase this Item",category='danger')       
    money={}
    have_money={}
    items =Item.query.filter_by(owner=None).all()
    purchase_side=Item.query.filter_by(owner=current_user.id).all()
    if purchase_side:
        for i in purchase_side:
            have_money[i.id]=money_format(i.price)
    if items:
        for i in items:
            money[i.id]=money_format(i.price)
    budget=money_format(current_user.budget)
    return render_template('market.html',items=items,money=money,budget=budget,buyer=purchase_side,have_money=have_money)

@app.route('/register',methods=['GET','POST'])
def register_page():
    form=Register_form()
    if request.method=="POST":
        if form.validate_on_submit():
            user=User(username=request.form['username'],email_address=request.form['email_address'],password=request.form['password1'])
            db.session.add(user)
            db.session.commit()
            session['username']=request.form['username']
            return redirect(url_for('login_page'))
        if form.errors!={}:
            for key,value in form.errors.items():
                flash(f'This an Error with creating a user:{value}',category='danger')
            return redirect(url_for('register_page'))
    return render_template('register.html',form=form)

@app.route('/login',methods=['GET','POST'])
def login_page():
    user_form=Login_form()
    if request.method=='POST':
        user=User.query.filter_by(email_address=request.form['email_address']).first()
        if user and user.email_address==request.form['email_address']:
            if bcrypt.check_password_hash(user.password_hash,request.form['password']):
                login_user(user)
                return redirect(url_for('market_page'))
            else:
                flash('Password is Wrong',category='danger')
        else:
            flash('Invaild Email so please Create a New',category='danger')
    return render_template('login.html',form=user_form)

@app.route('/logout')
def logout_page():
    logout_user()
    return redirect(url_for('login_page'))