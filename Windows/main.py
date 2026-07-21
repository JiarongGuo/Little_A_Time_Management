"""
    Little A Time Manager - A time managing tool for students.
    Copyright (C) 2026 Guo Jiarong (iakioi2011@outlook.com)

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""
import os.path
import sys
import time
import tkinter as tk
# noinspection PyUnusedImports
from tkinter import font as tkfont
from tkinter import messagebox as msg
from functools import wraps
from OpenSource import OS

# ============================== REMEMBER TO TURN IT OFF! ============================== #
DEVELOPING_FLAG = True
# ============================== REMEMBER TO TURN IT OFF! ============================== #


# noinspection PyPep8Naming
def DEV(func):
    @wraps(func)
    def wrapper(dev_message, *args, **kwargs):
        if DEVELOPING_FLAG:
            log = f'[DEV] {dev_message} called {func.__name__}('
            for x in args:
                log += f'{x}, '
            for k, v in kwargs:
                log += f'{k}={v}, '
            if args or kwargs:
                log = log[:-2]
            log += ')'
            print(log)
            return func(*args, **kwargs)
        else:
            msg.showerror('错误',
                          f'开发时使用的临时函数未被去除，请联系作者（iakioi2011@outlook.com或B站@AKer在此）,并提供以下信息：{os.linesep}'
                          f'{func.__name__}, {dev_message}')
            return None

    return wrapper


@DEV
def dummy():
    msg.showinfo("dummy", "dummy")


@DEV
def dev_var(s):
    return s


start_timest = 0
after_id = ''

# ── 配色 ──
BG_DARK = "#1a1a2e"
BG_MID = "#16213e"
BG_CARD = "#0f3460"
ACCENT = "#e94560"
ACCENT2 = "#00b4d8"
TEXT_WHITE = "#f0f0f0"
TEXT_DIM = "#8899aa"
BTN_GREEN = "#2ecc71"
BTN_RED = "#e74c3c"
BTN_YELLOW = "#f39c12"


def calculate(x):
    return x ** 2 / 360 + x / 12


def get_elapsed():
    if start_timest == 0:
        return "00:00"
    elapsed = int(time.time() - start_timest)
    m, s = divmod(elapsed, 60)
    return f"{m:02d}:{s:02d}"


def tick():
    text_wl.config(text=f"学习中...  {get_elapsed()}")
    # noinspection PyTypeChecker
    w_learn.after(1000, tick)


def start():
    # w_help.withdraw()
    w.withdraw()
    w_learn.deiconify()
    w_learn.attributes("-fullscreen", True)
    global start_timest
    start_timest = time.time()
    tick()


def pause():
    global start_timest, after_id
    elapsed = time.time() - start_timest
    learn_min = int(elapsed // 60)
    learn_sec = int(elapsed % 60)
    rest_time_raw = calculate(learn_min + learn_sec / 60)
    rest_min = int(rest_time_raw)
    rest_sec = int((rest_time_raw - rest_min) * 60)

    w_learn.attributes("-fullscreen", False)
    w_learn.withdraw()
    w_rest.deiconify()
    w_rest.attributes("-topmost", True)
    # noinspection PyTypeChecker
    after_id = w_rest.after(1000 * (rest_min * 60 + rest_sec), continue_)


def continue_():
    global after_id, start_timest
    if after_id != '':
        w_rest.after_cancel(after_id)
        after_id = ''
    w_rest.attributes("-topmost", False)
    w_rest.withdraw()
    w_learn.deiconify()
    w_learn.attributes("-fullscreen", True)
    start_timest = time.time()
    tick()


def stop():
    if after_id != '':
        w_rest.after_cancel(after_id)
    w_learn.destroy()
    w_rest.destroy()
    w_help.destroy()
    sys.exit()


def make_btn(parent, text, command, bg, fg="white", size=18):
    return tk.Button(
        parent, text=text, command=command,
        font=("微软雅黑", size, "bold"),
        bg=bg, fg=fg,
        activebackground=bg, activeforeground=fg,
        bd=0, padx=30, pady=10,
        cursor="hand2"
    )


def show_help():
    w_help.deiconify()
    w_help.transient(w)  # 移到这里，deiconify 之后
    w_help.grab_set()
    w.wait_window(w_help)


def show_help_usage():
    w_help_usage.deiconify()
    w_help_usage.transient(w_help)
    w_help_usage.grab_set()
    w_help.wait_window(w_help_usage)


def show_help_about():
    w_help_about.deiconify()
    w_help_about.transient(w_help)
    w_help_about.grab_set()
    w_help.wait_window(w_help_about)


# noinspection PyPep8Naming
def show_help_OS():
    w_help_OS.deiconify()
    w_help_OS.transient(w_help)
    w_help_OS.grab_set()
    w_help.wait_window(w_help_OS)


# ── 主窗口 ──
w = tk.Tk()
w.title("小A时间管理")
w.geometry("420x500")
w.configure(bg=BG_DARK)
w.resizable(False, False)
w.protocol("WM_DELETE_WINDOW", stop)

frame_main = tk.Frame(w, bg=BG_DARK)
frame_main.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame_main, text="⚡", font=("Segoe UI Emoji", 48), bg=BG_DARK, fg=ACCENT).pack(pady=(0, 10))
tk.Label(frame_main, text="小A时间管理", font=("微软雅黑", 28, "bold"), bg=BG_DARK, fg=TEXT_WHITE).pack()
tk.Label(frame_main, text="专注 · 休息 · 循环", font=("微软雅黑", 12), bg=BG_DARK, fg=TEXT_DIM).pack(pady=(4, 30))
make_btn(frame_main, "▶  开始专注", start, BTN_GREEN, size=20).pack(pady=10)
tk.Button(frame_main, text="?", font=("微软雅黑", 12, "bold"), bg=BG_DARK, fg=TEXT_WHITE, bd=0, padx=30, pady=10,
          cursor="hand2", command=show_help).pack(anchor="se", side="bottom")

# ── 学习窗口 ──
w_learn = tk.Toplevel(w)
w_learn.title("小A时间管理 - 专注中")
w_learn.configure(bg=BG_DARK)
w_learn.protocol("WM_DELETE_WINDOW", stop)

frame_learn = tk.Frame(w_learn, bg=BG_DARK)
frame_learn.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame_learn, text="📚", font=("Segoe UI Emoji", 56), bg=BG_DARK, fg=ACCENT).pack(pady=(0, 10))
text_wl = tk.Label(frame_learn, text="学习中...", font=("微软雅黑", 24, "bold"), bg=BG_DARK, fg=ACCENT2)
text_wl.pack(pady=10)
tk.Label(frame_learn, text="保持专注，完成后点击停止", font=("微软雅黑", 11), bg=BG_DARK, fg=TEXT_DIM).pack(pady=(0, 30))
make_btn(frame_learn, "⏹  停止", pause, BTN_RED).pack(pady=10)

# ── 休息窗口 ──
w_rest = tk.Toplevel(w)
w_rest.title("小A时间管理 - 休息中")
w_rest.geometry("420x400")
w_rest.configure(bg=BG_MID)
w_rest.resizable(False, False)
w_rest.protocol("WM_DELETE_WINDOW", stop)

frame_rest = tk.Frame(w_rest, bg=BG_MID)
frame_rest.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame_rest, text="☕", font=("Segoe UI Emoji", 56), bg=BG_MID, fg=BTN_YELLOW).pack(pady=(0, 10))
tk.Label(frame_rest, text="休息中...", font=("微软雅黑", 24, "bold"), bg=BG_MID, fg=BTN_GREEN).pack(pady=10)
tk.Label(frame_rest, text="放松一下，或跳过直接继续", font=("微软雅黑", 11), bg=BG_MID, fg=TEXT_DIM).pack(pady=(0, 30))
make_btn(frame_rest, "⏭  跳过休息", continue_, BTN_YELLOW, fg=BG_DARK).pack(pady=10)

# —— 帮助窗口 ——
w_help = tk.Toplevel(w)
w_help.title("小A时间管理 - 帮助")
w_help.geometry("420x400")
w_help.configure(bg=BG_DARK)
w_help.resizable(False, False)

frame_help = tk.Frame(w_help, bg=BG_DARK)
frame_help.place(relx=0.5, rely=0.5, anchor="center")

make_btn(frame_help, "使用帮助", show_help_usage, BTN_RED, fg=TEXT_WHITE).pack(pady=10)
make_btn(frame_help, "关于", show_help_about, BTN_YELLOW, fg=TEXT_WHITE).pack(pady=10)
make_btn(frame_help, "开放源代码许可", show_help_OS, BTN_GREEN, fg=TEXT_WHITE).pack(pady=10)

w_help_usage = tk.Toplevel(w_help)
w_help_usage.title("小A时间管理 - 使用帮助")
w_help_usage.geometry("420x400")
w_help_usage.configure(bg=BG_DARK)
w_help_usage.resizable(False, False)

frame_help_usage = tk.Frame(w_help_usage, bg=BG_DARK)
frame_help_usage.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame_help_usage, text="使用帮助", font=("微软雅黑", 24, "bold"), bg=BG_DARK, fg=ACCENT).pack(pady=(0, 10))
tk.Label(frame_help_usage, text=dev_var('help.w_usage.dummy', 'dummy'), font=("微软雅黑", 12), bg=BG_DARK,
         fg=TEXT_WHITE).pack(pady=(0, 10))

w_help_about = tk.Toplevel(w_help)
w_help_about.title("小A时间管理 - 关于")
w_help_about.geometry("420x400")
w_help_about.configure(bg=BG_DARK)
w_help_about.resizable(False, False)

frame_help_about = tk.Frame(w_help_about, bg=BG_DARK)
frame_help_about.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(frame_help_about, text="关于", font=("微软雅黑", 24, "bold"), bg=BG_DARK, fg=ACCENT).pack(pady=(0, 10))
tk.Label(frame_help_about, text=dev_var('help.w_about.dummy', 'dummy'), font=("微软雅黑", 12), bg=BG_DARK,
         fg=TEXT_WHITE).pack(pady=(0, 10))

w_help_OS = tk.Toplevel(w_help)
w_help_OS.title("小A时间管理 - 开放源代码许可")
w_help_OS.geometry("800x600")
w_help_OS.configure(bg=BG_DARK)
# w_help_OS.resizable(False, False)

frame_help_OS = tk.Frame(w_help_OS, bg=BG_DARK)
frame_help_OS.place(relx=0.5, rely=0.5, anchor="center")

# noinspection PyTypeChecker
scroll = tk.Scrollbar(frame_help_OS, orient=tk.VERTICAL)
# noinspection PyTypeChecker
scroll.pack(side=tk.RIGHT, fill=tk.Y)
txt = tk.Text(frame_help_OS, font=("微软雅黑", 12), bg=BG_DARK, fg=TEXT_WHITE, wrap="word", yscrollcommand=scroll.set)
txt.pack(pady=(0, 10), expand=True, fill="both")
scroll.config(command=txt.yview)
txt.insert(tk.END, OS)
# noinspection PyTypeChecker
txt.config(state=tk.DISABLED)

if __name__ == '__main__':
    w_learn.withdraw()
    w_rest.withdraw()
    w_help.withdraw()
    w_help_usage.withdraw()
    w_help_about.withdraw()
    w_help_OS.withdraw()
    w.mainloop()

# ============================== REMEMBER TO TURN DEV FLAG OFF! ============================== #
