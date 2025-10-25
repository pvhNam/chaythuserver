# Nằm ở file /app.py

import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

# Thiết lập thư mục "kho"
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Hàm kiểm tra đuôi file ảnh
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Route cho trang chủ (giống như bạn đã làm)
@app.route('/')
def home():
    return render_template('index.html')

# Route cho trang liên hệ
@app.route('/contact')
def contact():
    return render_template('contact.html')

# --- Đây là phần quan trọng cho Album ---

@app.route('/img')
def image_gallery():
    # 1. Đọc tất cả file ảnh từ "kho"
    image_names = []
    if os.path.exists(app.config['UPLOAD_FOLDER']):
        image_names = os.listdir(app.config['UPLOAD_FOLDER'])
    
    # 2. Gửi danh sách ảnh này cho 'img.html' để hiển thị
    return render_template('img.html', images=image_names)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'photo' not in request.files:
        return redirect(request.url)
    
    file = request.files['photo']
    
    if file.filename == '':
        return redirect(request.url)

    if file and allowed_file(file.filename):
        # Làm sạch tên file để bảo mật
        filename = secure_filename(file.filename)
        
        # 3. Lưu file vào "kho"
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        
        # 4. Quay lại trang album sau khi tải lên
        return redirect(url_for('image_gallery'))

    return redirect(request.url)

# Chạy ứng dụng
if __name__ == '__main__':
    # Tạo thư mục "kho" nếu chưa có
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(host='0.0.0.0', debug=True)