from flask import *
from forms import KYCForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # For CSRF

# routers
@app.route("/kyc",methods=["GET", "POST"])
def openAccount():
    kyc = KYCForm()
    if kyc.validate_on_submit():
        account = {
            kyc.fullName.name:kyc.fullName.data,
            kyc.email.name:kyc.email.data,
            kyc.aadhaar.name:kyc.aadhaar.data,
            kyc.pan.name:kyc.pan.data,
            kyc.passcode.name:kyc.passcode.data,
            kyc.accountType.name:kyc.accountType.data,
            kyc.branch.name:kyc.branch.data,
            kyc.terms.name:kyc.terms.data
        }
        print(account)
        return jsonify(account)
    return render_template('Kyc.html',form=kyc)

if __name__ == '__main__':
    app.run(debug=True)