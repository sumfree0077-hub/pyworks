import tkinter as tk
from tkinter import ttk


TERMS = {
    "CPU": "중앙처리장치입니다. 프로그램의 명령을 해석하고 연산을 수행합니다.",
    "RAM": "휘발성 메모리입니다. 컴퓨터가 실행 중인 프로그램과 데이터를 임시로 저장합니다.",
    "운영체제": "컴퓨터의 하드웨어와 소프트웨어를 관리하고 사용자와 컴퓨터를 연결하는 프로그램입니다.",
    "알고리즘": "문제를 해결하기 위해 정해진 순서대로 수행하는 절차나 방법입니다.",
    "데이터베이스": "데이터를 체계적으로 저장하고 쉽게 검색하거나 관리할 수 있도록 만든 시스템입니다.",
    "네트워크": "컴퓨터와 장치들이 서로 데이터를 주고받을 수 있도록 연결된 통신 체계입니다.",
    "IP 주소": "네트워크에서 장치를 식별하고 통신할 때 사용하는 주소입니다.",
    "URL": "인터넷에서 웹 페이지나 파일의 위치를 나타내는 주소입니다.",
    "브라우저": "웹 사이트를 열고 웹 콘텐츠를 볼 수 있게 해주는 프로그램입니다.",
    "서버": "다른 컴퓨터나 프로그램에 데이터 또는 서비스를 제공하는 컴퓨터나 프로그램입니다.",
    "클라우드": "인터넷을 통해 저장 공간이나 소프트웨어 같은 컴퓨팅 자원을 사용하는 방식입니다.",
    "인공지능": "컴퓨터가 학습, 추론, 문제 해결처럼 사람의 지능이 필요한 작업을 수행하도록 하는 기술입니다.",
    "소프트웨어": "컴퓨터에서 실행되는 프로그램과 관련 데이터를 통틀어 이르는 말입니다.",
    "하드웨어": "컴퓨터를 구성하는 모니터, 키보드, 저장 장치 등 물리적인 장치입니다.",
    "파일": "컴퓨터에서 이름을 붙여 저장한 데이터의 단위입니다.",
}


class ComputerTermsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("컴퓨터 용어 사전")
        self.root.geometry("680x420")
        self.root.minsize(520, 340)

        container = ttk.Frame(root, padding=16)
        container.pack(fill=tk.BOTH, expand=True)
        container.columnconfigure(0, weight=1)

        ttk.Label(
            container, text="컴퓨터 용어 사전", font=("맑은 고딕", 18, "bold")
        ).grid(row=0, column=0, sticky="w")
        ttk.Label(container, text="용어 또는 설명을 검색하세요.").grid(
            row=1, column=0, sticky="w", pady=(8, 4)
        )

        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(container, textvariable=self.search_var)
        search_entry.grid(row=2, column=0, sticky="new")
        self.search_var.trace_add("write", self.update_term_list)

        content = ttk.Frame(container)
        content.grid(row=3, column=0, sticky="nsew", pady=(12, 0))
        content.columnconfigure(0, weight=1)
        content.columnconfigure(1, weight=2)
        content.rowconfigure(0, weight=1)
        container.rowconfigure(3, weight=1)

        list_frame = ttk.Frame(content)
        list_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)

        self.term_list = tk.Listbox(list_frame, exportselection=False)
        self.term_list.grid(row=0, column=0, sticky="nsew")
        scrollbar = ttk.Scrollbar(
            list_frame, orient=tk.VERTICAL, command=self.term_list.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.term_list.configure(yscrollcommand=scrollbar.set)
        self.term_list.bind("<<ListboxSelect>>", self.show_definition)

        self.definition = tk.Text(
            content, wrap=tk.WORD, height=8, padx=12, pady=12, state=tk.DISABLED
        )
        self.definition.grid(row=0, column=1, sticky="nsew")

        self.update_term_list()
        search_entry.focus_set()

    def update_term_list(self, *_):
        query = self.search_var.get().strip().casefold()
        matches = [
            term
            for term, description in TERMS.items()
            if query in term.casefold() or query in description.casefold()
        ]

        self.term_list.delete(0, tk.END)
        for term in matches:
            self.term_list.insert(tk.END, term)

        if matches:
            self.term_list.selection_set(0)
            self.term_list.activate(0)
            self.set_definition(f"{matches[0]}\n\n{TERMS[matches[0]]}")
        else:
            self.set_definition("검색 결과가 없습니다.")

    def show_definition(self, _event):
        selection = self.term_list.curselection()
        if selection:
            term = self.term_list.get(selection[0])
            self.set_definition(f"{term}\n\n{TERMS[term]}")

    def set_definition(self, text):
        self.definition.configure(state=tk.NORMAL)
        self.definition.delete("1.0", tk.END)
        self.definition.insert("1.0", text)
        self.definition.configure(state=tk.DISABLED)


def main():
    root = tk.Tk()
    ComputerTermsApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
