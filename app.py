from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    issue_price = float(request.form['issue_price'])
    gmp = float(request.form['gmp'])
    company_pe = float(request.form['company_pe'])
    industry_pe = float(request.form['industry_pe'])
    qib = float(request.form['qib'])
    profit_growth = float(request.form['profit_growth'])

    score = 0

    # GMP logic
    if gmp / issue_price > 0.2:
        score += 2

    # Valuation logic
    if company_pe <= industry_pe:
        score += 1

    # QIB logic
    if qib > 10:
        score += 2

    # Profit growth logic
    if profit_growth > 15:
        score += 1

    if score >= 5:
        decision = "APPLY"
    elif score >= 3:
        decision = "RISKY"
    else:
        decision = "AVOID"

    listing_price = issue_price + gmp

    return render_template('result.html',
                           decision=decision,
                           score=score,
                           listing_price=listing_price)

if __name__ == '__main__':
    app.run(debug=True)
