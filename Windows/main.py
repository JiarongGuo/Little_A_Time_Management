import os.path
import sys
import time
import tkinter as tk
# noinspection PyUnusedImports
from tkinter import font as tkfont
from tkinter import messagebox as msg
from functools import wraps

# ============================== REMEMBER TO TURN IT OFF! ============================== #
DEVELOPING_FLAG = True
# ============================== REMEMBER TO TURN IT OFF! ============================== #


# noinspection PyPep8Naming
def DEV(func):
    @wraps(func)
    def wrapper(dev_message):
        if DEVELOPING_FLAG:
            func()
        else:
            msg.showerror('错误', f'开发时使用的临时函数未被去除，请联系作者（iakioi2011@outlook.com或B站@AKer在此）,并提供以下信息：{os.linesep}'
                          f'{func.__name__}, {dev_message}')
    return wrapper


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


@DEV
def dummy():
    msg.showinfo("dummy", "dummy")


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
# w_help.transient(w)
# tk.Label(w_help, text="TOD O", font=("微软雅黑", 24, "bold"), bg=BG_DARK, fg=TEXT_WHITE).pack(pady=10)  # T ODO
frame_help = tk.Frame(w_help, bg=BG_DARK)
frame_help.place(relx=0.5, rely=0.5, anchor="center")

make_btn(frame_help, "使用帮助", lambda: dummy('help.btn_usage'), BTN_RED, fg=TEXT_WHITE).pack(pady=10)
make_btn(frame_help, "关于", lambda: dummy('help.about'), BTN_YELLOW, fg=TEXT_WHITE).pack(pady=10)
make_btn(frame_help, "开放源代码许可", lambda: dummy('help.OS'), BTN_GREEN, fg=TEXT_WHITE).pack(pady=10)

if __name__ == '__main__':
    w_learn.withdraw()
    w_rest.withdraw()
    w_help.withdraw()
    w.mainloop()

# ============================== REMEMBER TO TURN DEV FLAG OFF! ============================== #
