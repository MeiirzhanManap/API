from flask import Flask, jsonify, request

app = Flask(__name__)

books = []
next_id = 1


@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)


@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    for book in books:
        if book['id'] == book_id:
            return jsonify(book)
    return jsonify({'error': 'Кітап табылмады'}), 404


@app.route('/books', methods=['POST'])
def add_book():
    global next_id
    data = request.get_json(force=True)  # <- важно, если Postman не отправляет заголовок JSON

    if not data or not all(k in data for k in ('title', 'author', 'year')):
        return jsonify({'error': 'Барлық өрістерді толтырыңыз: title, author, year'}), 400

    new_book = {
        'id': next_id,
        'title': data['title'],
        'author': data['author'],
        'year': data['year']
    }
    books.append(new_book)
    next_id += 1
    return jsonify(new_book), 201


@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json(force=True)
    for book in books:
        if book['id'] == book_id:
            book['title'] = data.get('title', book['title'])
            book['author'] = data.get('auhor', book['author'])
            book['year'] = data.get('year', book['year'])
            return jsonify(book)
    return jsonify({'error': 'Кітап табылмады'}), 404


@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    for i, book in enumerate(books):
        if book['id'] == book_id:
            deleted = books.pop(i)
            return jsonify({'message': f"{deleted['title']} жойылды"})
    return jsonify({'error': 'Кітап табылмады'}), 404

if __name__ == '__main__':
    app.run(debug=True)
