from flask import Flask, render_template, request, flash, redirect, url_for
import os

app = Flask(__name__)
app.secret_key = 'totonou_website_secret_key'

# 調味料商品データ
products = [
    {
        'id': 1,
        'name': '特製醤油',
        'description': '厳選された大豆と小麦を使用した、深い味わいの醤油です。',
        'price': 1200,
        'image': 'https://via.placeholder.com/300x200/8B4513/FFFFFF?text=特製醤油',
        'category': '醤油'
    },
    {
        'id': 2,
        'name': '自家製味噌',
        'description': '伝統的な製法で作られた、風味豊かな味噌です。',
        'price': 800,
        'image': 'https://via.placeholder.com/300x200/D2691E/FFFFFF?text=自家製味噌',
        'category': '味噌'
    },
    {
        'id': 3,
        'name': 'オリジナルドレッシング',
        'description': '野菜の新鮮さを引き立てる、さっぱりとした味わいのドレッシング。',
        'price': 600,
        'image': 'https://via.placeholder.com/300x200/228B22/FFFFFF?text=オリジナルドレッシング',
        'category': 'ドレッシング'
    },
    {
        'id': 4,
        'name': 'スパイスミックス',
        'description': '様々な料理に使える、オリジナルブレンドのスパイスです。',
        'price': 900,
        'image': 'https://via.placeholder.com/300x200/DC143C/FFFFFF?text=スパイスミックス',
        'category': 'スパイス'
    }
]

# 料理教室データ
classes = [
    {
        'id': 1,
        'title': '基本の和食料理教室',
        'description': '和食の基本となる料理を学びます。初心者の方も安心してご参加ください。',
        'date': '2024年4月15日（日）',
        'time': '10:00-12:00',
        'price': 3500,
        'capacity': 10,
        'image': 'https://via.placeholder.com/400x250/8B4513/FFFFFF?text=和食料理教室'
    },
    {
        'id': 2,
        'title': '季節の野菜を使った料理教室',
        'description': '旬の野菜を活かしたヘルシーな料理を学びましょう。',
        'date': '2024年4月22日（日）',
        'time': '14:00-16:00',
        'price': 4000,
        'capacity': 8,
        'image': 'https://via.placeholder.com/400x250/228B22/FFFFFF?text=野菜料理教室'
    },
    {
        'id': 3,
        'title': 'おもてなし料理教室',
        'description': '大切な人をもてなすための料理を学びます。特別な日のためのレッスンです。',
        'date': '2024年4月29日（日）',
        'time': '10:00-13:00',
        'price': 5000,
        'capacity': 6,
        'image': 'https://via.placeholder.com/400x250/D2691E/FFFFFF?text=おもてなし料理'
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/products')
def products_page():
    return render_template('products.html', products=products)

@app.route('/classes')
def classes_page():
    return render_template('classes.html', classes=classes)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        # ここではコンソールに出力するだけ（実際の運用ではメール送信など）
        print(f"お問い合わせ受付: {name} ({email}) - {message}")

        flash('お問い合わせを受け付けました。ありがとうございます！', 'success')
        return redirect(url_for('contact'))

    return render_template('contact.html')

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return render_template('product_detail.html', product=product)
    return '商品が見つかりません', 404

@app.route('/class/<int:class_id>')
def class_detail(class_id):
    class_info = next((c for c in classes if c['id'] == class_id), None)
    if class_info:
        return render_template('class_detail.html', class_info=class_info)
    return '教室情報が見つかりません', 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)