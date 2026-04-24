from flask import Flask, render_template_string, request

app = Flask(__name__)

# मुख्य पेज (Home Page) जहाँ फॉर्म दिखेगा
@app.route('/')
def index():
    html_content = """
    <html>
        <head><title>File Upload</title></head>
        <body>
            <form action="/greet" method="post">
                अपना नाम दर्ज करें: <input type="text" name="username">
                <input type="submit" value="Submit">
            </form>
        </body>
    </html>
    """
    return render_template_string(html_content)

# फॉर्म सबमिट होने के बाद का पेज
@app.route('/greet', methods=['POST'])
def greet():
    # फॉर्म से नाम प्राप्त करना
    name = request.form.get('username')
    return f"<h1>नमस्ते, {name}! आपका स्वागत है।</h1>"

if __name__ == "__main__":
    app.run(debug=True)