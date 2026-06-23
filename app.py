from flask import Flask, render_template, request, jsonify
from scraper import scrape_category_page, scrape_product_page, fetch_product_info
from contest_scraper import fetch_contest_info
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/members")
def members():
    officers = [
        {"name": "黃傑瑞", "role": "隊長、文書組"},
        {"name": "黃承笙", "role": "工程組(控制)"},
        {"name": "劉禹邦", "role": "公關組"},
        {"name": "潘冠瑋", "role": "總務組"},
        {"name": "劉東諺", "role": "工程組(機構)"},
    ]

    reserves = [
        {"name": "沈楷迪", "role": "工程組(控制)儲備幹部"},
        {"name": "李宗勳", "role": "工程組(機構)儲備幹部"},
        {"name": "湯晉昇", "role": "工程組(控制)儲備幹部"},
        {"name": "藍士恩", "role": "文書儲備幹部"},
        {"name": "許翊軒", "role": "總務儲備幹部"},
        {"name": "林柏瑜", "role": "公關儲備幹部"},
        {"name": "邱月", "role": "美宣儲備幹部"},
    ]

    return render_template("members.html", officers=officers, reserves=reserves)

@app.route("/parts")
def parts():
    return render_template("parts.html")

@app.route("/parts/<category>")
def parts_category(category):
    parts_data = {
        "structure": {
            "title": "結構元件",
            "items": [
                {"name": "輪子", "model": "65mm Wheel", "quantity": 4},
                {"name": "支架", "model": "L-bracket", "quantity": 6},
                {"name": "鋁擠型", "model": "2020 Aluminum Profile", "quantity": 4},
                {"name": "螺絲", "model": "M3、M4、M5", "quantity": 20},
                {"name": "螺帽", "model": "M3、M4、M5", "quantity": 20}
            ]
        },
        "power": {
            "title": "動力元件",
            "items": [
                {"name": "伺服馬達", "model": "MG996R", "quantity": 4},
                {"name": "伺服馬達", "model": "SG90", "quantity": 2},
                {"name": "直流馬達", "model": "TT Motor", "quantity": 10}
            ]
        },
        "driver": {
            "title": "驅動板",
            "items": [
                {"name": "Arduino UNO", "model": "R4", "quantity": 6},
                {"name": "Arduino MEGA", "model": "R3", "quantity": 2},
                {"name": "ESP32", "model": "DevKit V1", "quantity": 2},
                {"name": "Motor Driver", "model": "L298N", "quantity": 8}
            ]
        }
    }

    data = parts_data.get(category)
    if data is None:
        return "找不到這個分類", 404

    return render_template("parts_category.html", title=data["title"], items=data["items"])

# @app.route("/grab_tool")
# def grab_tool():
#     return render_template("grab_tool.html")

# @app.route("/api/grab-part", methods=["POST"])
# def grab_part():
#     data = request.get_json(silent=True) or {}
#     url = data.get("url", "").strip()

#     if not url:
#         return jsonify({"status": "error", "message": "請輸入有效網址"}), 400

#     try:
#         scraped_data = fetch_product_info(url)
#         return jsonify(scraped_data)
#     except Exception as e:
#         return jsonify({"status": "error", "message": f"抓取失敗：{str(e)}"}), 500


# @app.route("/classify", methods=["GET", "POST"])
# def classify():
#     if request.method == "POST":
#         url = request.form.get("url", "").strip()
#         if not url:
#             return render_template("classify.html", error="請輸入網址")

#         try:
#             data = scrape_category_page(url)
#             return render_template("subcategories.html", data=data)
#         except Exception as e:
#             return render_template("classify.html", error=f"抓取失敗：{str(e)}")

#     return render_template("classify.html")

# @app.route("/products", methods=["GET"])
# def products():
#     url = request.args.get("url", "").strip()
#     if not url:
#         return "請提供網址", 400

#     try:
#         data = scrape_product_page(url)
#         return render_template("products.html", data=data)
#     except Exception as e:
#         return f"抓取失敗：{str(e)}", 500

# @app.route("/contest_tool")
# def contest_tool():
#     return render_template("contest_tool.html")

# @app.route("/api/grab-contest", methods=["POST"])
# def grab_contest():
#     data = request.get_json(silent=True) or {}
#     url = data.get("url", "").strip()

#     if not url:
#         return jsonify({"status": "error", "message": "請輸入有效網址"}), 400

#     result = fetch_contest_info(url)
#     return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
