from flask import Flask, request

app = Flask(__name__)

@app.route('/ussd', methods=['POST'])
def ussd():
    text = request.form.get('text', '')

    # MAIN MENU
    if text == '':
        response = "CON Welcome to DATAPAY\n"
        response += "Turn Unused Data into Water\n"
        response += "1. Convert Data\n"
        response += "2. Check DataCoins Balance\n"
        response += "3. Buy Water\n"
        response += "4. Help"

    # 1. CONVERT DATA - Ask amount
    elif text == '1':
        response = "CON Enter unused data amount:\n"
        response += "e.g. 500MB or 1GB"

    # 1. CONVERT DATA - Give DataCoins
    elif text.startswith('1*'):
        amount = text.split('*')[1].upper()
        # Simple rate: 1GB = 40 DataCoins, 500MB = 20 DataCoins
        if '2GB' in amount or '2 GB' in amount:
            coins = 80
        elif '1GB' in amount or '1 GB' in amount:
            coins = 40
        elif '500' in amount:
            coins = 20
        else:
            coins = 20
        response = f"END You received {coins} DataCoins for {amount}!\n"
        response += "Dial *384*36780# to buy water."

    # 2. CHECK BALANCE
    elif text == '2':
        response = "END Your DataCoins balance is: 40 DataCoins.\n"
        response += "Dial *384*36780# to buy water."

    # 3. BUY WATER - Ask litres
    elif text == '3':
        response = "CON How many litres?\n"
        response += "1. 5L - 20 DataCoins\n"
        response += "2. 10L - 35 DataCoins\n"
        response += "3. 25L - 80 DataCoins"

    # 3. BUY WATER - Give voucher
    elif text.startswith('3*'):
        choice = text.split('*')[1]
        litres = {'1': '5L', '2': '10L', '3': '25L'}.get(choice, '5L')
        response = f"END Water voucher sent! {litres} water.\n"
        response += "Show this SMS at water shop."

    # 4. HELP
    elif text == '4':
        response = "END DATAPAY Help:\n"
        response += "Convert unused data to DataCoins to buy water.\n"
        response += "Call: 073 532 4247"

    else:
        response = "END Invalid choice. Dial *384*36780# again."

    return response

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
