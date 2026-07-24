from tkinter import *
from tkinter.filedialog import *
window=Tk()
window.title("Notepad")
window.geometry("400x400")
window.resizable(False,False)

menu=Menu(window) #최상위 메뉴
menu_1=Menu(menu,tearoff=0) #하위메뉴 1
menu_1.add_command(label="새 파일")
menu_1.add_command(label="저장")
menu_1.add_separator()#구분선
menu_1.add_command(label="종료",command=window.destroy)
menu_1.add_cascade(label="파일",menu=menu_1)

menu_2=Menu(menu,tearoff=0) #하위메뉴 2
menu_2.add_command(label="만든 이")
menu_2.add_cascade(label="만든 이",menu=menu_2)

window.config(menu=menu) #메뉴를 창에 추가
window.mainloop()