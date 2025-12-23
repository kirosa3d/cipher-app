from flask import Flask, render_template, request

app = Flask(__name__)

# Alphabet for ciphers
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def caesar_encrypt(text, shift):
    result = ''
    for char in text.upper():
        if char in ALPHABET:
            index = (ALPHABET.index(char) + shift) % 26
            result += ALPHABET[index]
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def vigenere_encrypt(text, key):
    result = ''
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[key_index % len(key)].upper())
            index = (ALPHABET.index(char) + shift) % 26
            result += ALPHABET[index]
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ''
    key_index = 0
    for char in text.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[key_index % len(key)].upper())
            index = (ALPHABET.index(char) - shift) % 26
            result += ALPHABET[index]
            key_index += 1
        else:
            result += char
    return result

def playfair_encrypt(text, key):
    # Basic Playfair implementation
    # Remove spaces and J=I
    text = text.upper().replace('J', 'I').replace(' ', '')
    key = key.upper().replace('J', 'I')
    # Create matrix
    matrix = []
    used = set()
    for char in key + ALPHABET:
        if char not in used and char != 'J':
            matrix.append(char)
            used.add(char)
        if len(matrix) == 25:
            break
    # Pair text
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            b = 'X'
            i += 1
        else:
            i += 2
        pairs.append((a, b))
    # Encrypt
    result = ''
    for a, b in pairs:
        if a in matrix and b in matrix:
            row_a = matrix.index(a) // 5
            col_a = matrix.index(a) % 5
            row_b = matrix.index(b) // 5
            col_b = matrix.index(b) % 5
            if row_a == row_b:
                result += matrix[row_a*5 + (col_a+1)%5] + matrix[row_b*5 + (col_b+1)%5]
            elif col_a == col_b:
                result += matrix[((row_a+1)%5)*5 + col_a] + matrix[((row_b+1)%5)*5 + col_b]
            else:
                result += matrix[row_a*5 + col_b] + matrix[row_b*5 + col_a]
        else:
            result += a + b
    return result

def hill_encrypt(text, key):
    # Basic 2x2 Hill cipher
    # Key is 4 letters, e.g. 'ABCD'
    if len(key) != 4:
        return "Key must be 4 letters"
    text = text.upper().replace(' ', '')
    if len(text) % 2 != 0:
        text += 'X'
    matrix = [[ALPHABET.index(key[0]), ALPHABET.index(key[1])],
              [ALPHABET.index(key[2]), ALPHABET.index(key[3])]]
    result = ''
    for i in range(0, len(text), 2):
        a = ALPHABET.index(text[i])
        b = ALPHABET.index(text[i+1])
        c = (matrix[0][0]*a + matrix[0][1]*b) % 26
        d = (matrix[1][0]*a + matrix[1][1]*b) % 26
        result += ALPHABET[c] + ALPHABET[d]
    return result

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/caesar', methods=['GET', 'POST'])
def caesar():
    result = ''
    if request.method == 'POST':
        text = request.form['text']
        key = int(request.form['key'])
        action = request.form.get('action', 'encrypt')
        if action == 'decrypt':
            result = caesar_decrypt(text, key)
        else:
            result = caesar_encrypt(text, key)
    return render_template('caesar.html', result=result)

@app.route('/playfair', methods=['GET', 'POST'])
def playfair():
    result = ''
    if request.method == 'POST':
        text = request.form['text']
        key = request.form['key']
        result = playfair_encrypt(text, key)
    return render_template('playfair.html', result=result)

@app.route('/vigenere', methods=['GET', 'POST'])
def vigenere():
    result = ''
    if request.method == 'POST':
        text = request.form['text']
        key = request.form['key']
        action = request.form.get('action', 'encrypt')
        if action == 'decrypt':
            result = vigenere_decrypt(text, key)
        else:
            result = vigenere_encrypt(text, key)
    return render_template('vigenere.html', result=result)

@app.route('/hill', methods=['GET', 'POST'])
def hill():
    result = ''
    if request.method == 'POST':
        text = request.form['text']
        key = request.form['key']
        result = hill_encrypt(text, key)
    return render_template('hill.html', result=result)

if __name__ == '__main__':
    app.run()
