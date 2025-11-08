from flask import Flask, render_template, request

app = Flask(__name__)

# ==========================
# 🔐 CAESAR CIPHER
# ==========================
def caesar_encrypt(text, shift):
    result = ""
    for char in text.upper():
        if char.isalpha():
            result += chr(((ord(char) - 65 + shift) % 26) + 65)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, 26 - (shift % 26))

# ==========================
# 🔐 VIGENÈRE CIPHER
# ==========================
def vigenere_encrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    j = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[j % len(key)]) - 65
            result += chr(((ord(c) - 65 + shift) % 26) + 65)
            j += 1
        else:
            result += c
    return result

def vigenere_decrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    j = 0
    for c in text:
        if c.isalpha():
            shift = ord(key[j % len(key)]) - 65
            result += chr(((ord(c) - 65 - shift + 26) % 26) + 65)
            j += 1
        else:
            result += c
    return result


# ==========================
# 🌐 ROUTE WEB
# ==========================
@app.route("/", methods=["GET", "POST"])
def index():
    hasil = ""
    if request.method == "POST":
        metode = request.form["metode"]
        aksi = request.form["aksi"]
        teks = request.form["teks"]
        kunci1 = request.form["kunci1"]
        kunci2 = request.form["kunci2"]

        # 🔹 Mode Caesar
        if metode == "caesar":
            shift = int(kunci1)
            hasil = caesar_encrypt(teks, shift) if aksi == "enkripsi" else caesar_decrypt(teks, shift)

        # 🔹 Mode Vigenere
        elif metode == "vigenere":
            hasil = vigenere_encrypt(teks, kunci2) if aksi == "enkripsi" else vigenere_decrypt(teks, kunci2)

        # 🔹 Mode Kombinasi Caesar + Vigenere
        elif metode == "combine":
            shift = int(kunci1)
            if aksi == "enkripsi":
                step1 = caesar_encrypt(teks, shift)
                hasil = vigenere_encrypt(step1, kunci2)
            else:
                step1 = vigenere_decrypt(teks, kunci2)
                hasil = caesar_decrypt(step1, shift)

    return render_template("index.html", hasil=hasil)


if __name__ == "__main__":
    app.run(debug=True)
