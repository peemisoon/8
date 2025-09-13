from tkinter import *
import qrcode
from PIL import ImageTk, Image


def generate_qr():
    name = name_entry.get()
    link = link_entry.get()

    if name.strip() == "" or link.strip() == "":
        result_label.config(text="⚠ กรุณากรอกข้อมูลให้ครบ", fg="red")
    else:
        file_name = name + ".png"

        
        qr_img = qrcode.make(link)
        qr_img.save(file_name)

        result_label.config(text=f"✅ สร้าง {file_name} สำเร็จ", fg="green")

        
        img = Image.open(file_name)
        img = img.resize((200, 200))
        img = ImageTk.PhotoImage(img)
        qr_label.config(image=img)
        qr_label.image = img  


root = Tk()
root.title("QRCode Generator")
canvas = Canvas(root, width=400, height=500)
canvas.pack()

app_label = Label(root, text="QRCode Generator", font=('Arial', 20, 'bold'))
canvas.create_window(200, 50, window=app_label)

name_label = Label(root, text="ชื่อคิวอาร์โค้ด")
canvas.create_window(200, 100, window=name_label)

name_entry = Entry(root)
canvas.create_window(200, 130, window=name_entry)

link_label = Label(root, text="URL")
canvas.create_window(200, 160, window=link_label)

link_entry = Entry(root)
canvas.create_window(200, 180, window=link_entry)

button = Button(text="สร้างคิวอาร์โค้ด", command=generate_qr)
canvas.create_window(200, 230, window=button)

result_label = Label(root, text="")
canvas.create_window(200, 270, window=result_label)

qr_label = Label(root)
canvas.create_window(200, 380, window=qr_label)

root.mainloop()
