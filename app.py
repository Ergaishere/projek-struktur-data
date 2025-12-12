from flask import Flask, render_template, request
from models.motor import Motor
from structures.max_heap import MaxHeap
from structures.bst import BinarySearchTree
from database import init_db, insert_motor, get_all_motor, delete_motor_by_plat

app = Flask(__name__)

heap = MaxHeap()
bst = BinarySearchTree()

init_db()


def load_data_from_db():
    rows = get_all_motor()
    for plat, nama, kerusakan, tingkat in rows:
        motor = Motor(nama, plat, kerusakan, tingkat)
        bst.insert(plat, motor)
        heap.insert(motor)


load_data_from_db()


@app.route("/", methods=["GET", "POST"])
def index():
    last_called = None
    search_result = None
    error = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add":
            nama = request.form["nama"]
            plat = request.form["plat"]
            kerusakan = request.form["kerusakan"]
            tingkat = int(request.form["tingkat"])

            if bst.search(plat):
                error = "Nomor plat sudah terdaftar!"
            else:
                motor = Motor(nama, plat, kerusakan, tingkat)
                heap.insert(motor)
                bst.insert(plat, motor)
                insert_motor(motor)

        elif action == "call":
            last_called = heap.extract_max()

        elif action == "search":
            plat = request.form["plat"]
            search_result = bst.search(plat)

        elif action == "delete":
            plat = request.form["plat"]
            if not bst.search(plat):
                error = "Data motor tidak ditemukan!"
            else:
                bst.delete(plat)
                heap.delete_by_plat(plat)
                delete_motor_by_plat(plat)
                error = "Data motor berhasil dihapus."

    return render_template(
        "index.html",
        queue=heap.get_all(),
        motors=bst.inorder(),
        last_called=last_called,
        search_result=search_result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)