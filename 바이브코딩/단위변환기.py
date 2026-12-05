import math
import tkinter as tk
from tkinter import messagebox, ttk


UNITS = {
    "길이": {
        "밀리미터 (mm)": 0.001,
        "센티미터 (cm)": 0.01,
        "미터 (m)": 1,
        "킬로미터 (km)": 1000,
        "인치 (in)": 0.0254,
        "피트 (ft)": 0.3048,
    },
    "무게": {
        "밀리그램 (mg)": 0.000001,
        "그램 (g)": 0.001,
        "킬로그램 (kg)": 1,
        "톤 (t)": 1000,
        "파운드 (lb)": 0.45359237,
    },
    "부피": {
        "밀리리터 (mL)": 0.001,
        "리터 (L)": 1,
        "세제곱미터 (m³)": 1000,
        "미국 갤런 (gal)": 3.785411784,
    },
    "시간": {
        "초 (s)": 1,
        "분 (min)": 60,
        "시간 (h)": 3600,
        "일 (day)": 86400,
    },
    "온도": {
        "섭씨 (°C)": None,
        "화씨 (°F)": None,
        "켈빈 (K)": None,
    },
}


def convert_value(value, category, from_unit, to_unit):
    if category == "온도":
        if from_unit == "섭씨 (°C)":
            celsius = value
        elif from_unit == "화씨 (°F)":
            celsius = (value - 32) * 5 / 9
        else:
            celsius = value - 273.15

        if to_unit == "섭씨 (°C)":
            return celsius
        if to_unit == "화씨 (°F)":
            return celsius * 9 / 5 + 32
        return celsius + 273.15

    units = UNITS[category]
    return value * units[from_unit] / units[to_unit]


class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("단위 변환기")
        self.root.resizable(False, False)

        frame = ttk.Frame(root, padding=24)
        frame.grid(row=0, column=0, sticky="nsew")
        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)

        ttk.Label(frame, text="단위 변환기", font=("맑은 고딕", 18, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 16)
        )

        ttk.Label(frame, text="변환 종류").grid(row=1, column=0, columnspan=2, sticky="w")
        self.category = tk.StringVar(value="길이")
        category_box = ttk.Combobox(
            frame,
            textvariable=self.category,
            values=list(UNITS),
            state="readonly",
            width=34,
        )
        category_box.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(4, 12))
        category_box.bind("<<ComboboxSelected>>", self.update_units)

        ttk.Label(frame, text="변환할 값").grid(row=3, column=0, columnspan=2, sticky="w")
        self.value = tk.StringVar()
        self.value_entry = ttk.Entry(frame, textvariable=self.value, width=36)
        self.value_entry.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(4, 12))

        ttk.Label(frame, text="변환 전").grid(row=5, column=0, sticky="w")
        ttk.Label(frame, text="변환 후").grid(row=5, column=1, sticky="w")
        self.from_unit = tk.StringVar()
        self.to_unit = tk.StringVar()
        self.from_box = ttk.Combobox(
            frame, textvariable=self.from_unit, state="readonly", width=22
        )
        self.from_box.grid(row=6, column=0, sticky="ew", padx=(0, 6), pady=(4, 16))
        self.to_box = ttk.Combobox(
            frame, textvariable=self.to_unit, state="readonly", width=22
        )
        self.to_box.grid(row=6, column=1, sticky="ew", padx=(6, 0), pady=(4, 16))

        ttk.Button(frame, text="변환하기", command=self.convert).grid(
            row=7, column=0, columnspan=2, sticky="ew"
        )
        self.result = ttk.Label(
            frame,
            text="값을 입력하고 변환하기를 누르세요.",
            font=("맑은 고딕", 11),
            wraplength=360,
        )
        self.result.grid(row=8, column=0, columnspan=2, sticky="w", pady=(16, 0))

        self.update_units()
        self.value_entry.bind("<Return>", self.convert)
        self.value_entry.focus_set()

    def update_units(self, _event=None):
        units = list(UNITS[self.category.get()])
        self.from_box.configure(values=units)
        self.to_box.configure(values=units)
        self.from_unit.set(units[0])
        self.to_unit.set(units[1])
        self.result.configure(text="값을 입력하고 변환하기를 누르세요.")

    def convert(self, _event=None):
        try:
            value = float(self.value.get())
        except ValueError:
            messagebox.showerror("입력 오류", "변환할 값에 숫자를 입력해 주세요.")
            self.value_entry.focus_set()
            return

        if not math.isfinite(value):
            messagebox.showerror("입력 오류", "유한한 숫자를 입력해 주세요.")
            self.value_entry.focus_set()
            return

        converted = convert_value(
            value,
            self.category.get(),
            self.from_unit.get(),
            self.to_unit.get(),
        )
        self.result.configure(
            text=f"{value:g} {self.from_unit.get()} = {converted:.10g} {self.to_unit.get()}"
        )


def main():
    root = tk.Tk()
    UnitConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
