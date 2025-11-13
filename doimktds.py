import tkinter as tk
from tkinter import messagebox, simpledialog
import requests
import random
import time

def delay(seconds):
    time.sleep(seconds)

def random_string(length):
    return ''.join(random.choice("qetyuiopadghklzcvbnmQETYUIOPA") for _ in range(length))

def dang_nhap(username, password):
    url = 'https://traodoisub.com/scr/login.php'
    data = {'username': username, 'password': password}
    headers = {
        'content-type': 'application/x-www-form-urlencoded; charset=UTF-8',
        'referer': 'https://traodoisub.com/',
        'user-agent': 'Mozilla/5.0',
        'x-requested-with': 'XMLHttpRequest'
    }
    try:
        response = requests.post(url, data=data, headers=headers, timeout=10, allow_redirects=False)
        if '"success":true' in response.text:
            cookie = response.headers.get('Set-Cookie').split(';')[0]
            return cookie
    except:
        return False
    return False

def check_user(cookie):
    url = 'https://traodoisub.com/view/setting/load.php'
    headers = {
        'cookie': cookie,
        'referer': 'https://traodoisub.com/view/setting/',
        'user-agent': 'Mozilla/5.0',
        'x-requested-with': 'XMLHttpRequest'
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if '"tokentds":"' in response.text:
            return response.json()
    except:
        return False
    return False

def doipass(cookie, old_password, new_password):
    url = 'https://traodoisub.com/scr/doipass.php'
    data = {
        'oldpass': old_password,
        'newpass': new_password,
        'renewpass': new_password
    }
    headers = {
        'cookie': cookie,
        'referer': 'https://traodoisub.com/view/setting/',
        'user-agent': 'Mozilla/5.0',
        'x-requested-with': 'XMLHttpRequest'
    }
    try:
        response = requests.post(url, data=data, headers=headers, timeout=10)
        return response.text == "0"
    except:
        return False

def xu_ly_tai_khoan():
    list_acc = text_input.get("1.0", tk.END).strip().split("\n")
    new_password = simpledialog.askstring("Mật khẩu mới", "Nhập mật khẩu mới bạn muốn đặt cho tất cả tài khoản (để trống nếu muốn random khi cần):")
    string_acc = ""
    log.delete("1.0", tk.END)

    for acc in list_acc:
        if "|" not in acc:
            continue
        username, password = acc.strip().split("|")
        log.insert(tk.END, f"🔄 Đang xử lý: {username}\n")
        root.update()

        cookie = dang_nhap(username, password)
        if not cookie:
            log.insert(tk.END, f"❌ Đăng nhập thất bại: {username}\n")
            continue

        log.insert(tk.END, f"✅ Đăng nhập thành công: {username}\n")
        check_data = check_user(cookie)
        if not check_data:
            log.insert(tk.END, f"⚠️ Không thể kiểm tra user: {username}\n")
            continue

        # Thử đổi mật khẩu tối đa 3 lần
        success = False
        final_password = new_password if new_password else None
        for attempt in range(3):
            if not final_password:
                final_password = "Herlys-" + random_string(8)
            if doipass(cookie, password, final_password):
                success = True
                break
            delay(1)

        if success:
            log.insert(tk.END, f"🔐 Đổi mật khẩu thành công: {final_password}\n")
            string_acc += f"{username}|{final_password}|{check_data.get('xu')}|{check_data.get('tokentds')}\n"
        else:
            log.insert(tk.END, f"❌ Đổi mật khẩu thất bại sau 3 lần thử: {username}\n")

        log.insert(tk.END, "-"*40 + "\n")
        root.update()
        delay(1)

    with open("list_save.txt", "w") as f:
        f.write(string_acc)
    messagebox.showinfo("Hoàn tất", "Xử lý xong tất cả tài khoản!")

# GUI setup
root = tk.Tk()
root.title("KhangDevx - Quản lý tài khoản TDS")
root.geometry("700x500")
root.configure(bg="#1e1e1e")

tk.Label(root, text="Nhập danh sách tài khoản (username|password):", fg="white", bg="#1e1e1e", font=("Arial", 12)).pack(pady=10)
text_input = tk.Text(root, height=10, width=80, bg="#2e2e2e", fg="white", insertbackground="white")
text_input.pack()

tk.Button(root, text="Bắt đầu xử lý", command=xu_ly_tai_khoan, bg="#00cc66", fg="white", font=("Arial", 12)).pack(pady=10)

log = tk.Text(root, height=15, width=80, bg="#2e2e2e", fg="#00ffff", insertbackground="white")
log.pack()

tk.Label(root, text="© KhangDevx | Zalo: https://zalo.me/g/nguadz335 | YTB: REVIEWTOOL247NDK", fg="#888", bg="#1e1e1e", font=("Arial", 10)).pack(pady=5)

root.mainloop()
