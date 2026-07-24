from tkinter import *
from tkinter.filedialog import *

# user defined function

#text창을 아무것도 안 쓰인 상태로 유지
def new_file():
    text_area.delete(1.0,END) #delete 함수는 내용을 다 삭제하고 창을 띄운다

# 현재 쓰여진내용을 파일로 저장
def save_file():
    f=asksaveasfile(mode="w",defaultextension=".txt",filetypes=[('Text files','.txt')])
    text_save=str(text_area.get(1.0,END))  #처음부터 끝까지 뭐가 쓰였는지를 str 로 받아온다
    f.write(text_save)
    f.close()

# 누가 만들었는지 보여주는 창을 별도로 띄우기
def maker():
    help_view=Toplevel(window) # 따로 메시지창 띄우기
    help_view.geometry("300x50")
    help_view.title("만든이")
    lb=Label(help_view,text="yjw 이 만든 메모장입니다.")
    lb.pack()

window=Tk()
window.title("Notepad")
window.geometry("400x400")
window.resizable(False,False)

menu=Menu(window) #최상위 메뉴
menu_1=Menu(menu,tearoff=0) #하위메뉴 1
menu_1.add_command(label="새 파일",command=new_file) #사용할 new_file() 함수
menu_1.add_command(label="저장",command=save_file) #사용할 save_file()함수
menu_1.add_separator()#구분선
menu_1.add_command(label="종료",command=window.destroy)
menu.add_cascade(label="파일",menu=menu_1)

menu_2=Menu(menu,tearoff=0) #하위메뉴 2
menu_2.add_command(label="만든 이",command=maker)
menu.add_cascade(label="만든 이",menu=menu_2)


text_area=Text(window) #텍스트 입력창

#첫번째 행과 첫번째 열에 가중치를 둠
window.grid_rowconfigure(0,weight=1)
window.grid_columnconfigure(0,weight=1)

#텍스트 입력창으로 가득 채운다
text_area.grid(sticky=N+E+S+W)

window.config(menu=menu) #메뉴를 창에 추가
window.mainloop()