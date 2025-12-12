from flask import Flask, render_template, request
import pickle
import numpy as np

popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('books.pkl', 'rb'))
similarity_score = pickle.load(open('similarity_scores.pkl', 'rb'))

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html',
                           book_name=list(popular_df['Book-Title'].values),
                           author=list(popular_df['Book-Author'].values),
                           image_url=list(popular_df['Image-URL-M'].values),
                           votes=list(popular_df['num-ratings'].values),
                           rating=list(popular_df['avg-ratings'].values)
                           )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_books', methods=['POST'])
@app.route('/recommend_books', methods=['POST'])
def recommend():
    user_input = request.form.get('user-input')
    
    try:
        index = np.where(pt.index == user_input)[0][0]
    except IndexError:
        return "Book not found. Please try again."

    similar_items = sorted(list(enumerate(similarity_score[index])), key=lambda x: x[1], reverse=True)[1:6]
    
    data = []
    for i in similar_items:
        item = []
        book_title = pt.index[i[0]]

        temp_df = books[books['Book-Title'] == book_title]

        item.append(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values)[0])   # Title
        item.append(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values)[0])  # Author
        item.append(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values)[0])  # Image

        # ⭐ Add buy link (Amazon search)
        buy_link = "https://www.amazon.in/s?k=" + book_title.replace(" ", "+")
        item.append(buy_link)

        data.append(item)

    return render_template('recommend.html', data=data)

@app.route('/contact')
def contact_us():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)

