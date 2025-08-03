from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import csv
from tkinter import filedialog
from student import Student 

mydata=[]
class Attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        #=================variables====================
        self.var_atten_id=StringVar()
        self.var_atten_status=StringVar()
        self.var_roll=StringVar()
        self.var_name=StringVar()
        self.var_dep=StringVar()
        self.var_time=StringVar()
        self.var_date=StringVar()
        self.csv_file_path = None
        self.my_object= Student(root)


        #first image
        img=Image.open(r"facerecogsys\college_images\smart-attendance.jpg")
        img=img.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=800,height=200)

        #second image
        img1=Image.open(r"facerecogsys\college_images\iStock-182059956_18390_t12.jpg")
        img1=img1.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=800,y=0,width=800,height=200)

        #bg image
        img3=Image.open(r"facerecogsys\college_images\wp2551980.jpg")
        img3=img3.resize((1530,710),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=200,width=1530,height=710)

        title_lbl=Label(bg_img,text="ATTENDANCE MANAGEMENT SYSTEM",font=('times new roman',35,'bold'),bg='white',fg='darkgreen')
        title_lbl.place(x=0,y=0,width=1530,height=45)

        main_frame=Frame(bg_img,bd=2)
        main_frame.place(x=20,y=50,width=1480,height=600)
        
        #left label frame
        Left_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text='Student Attendance Details',font=('times new roman',12,'bold'))
        Left_frame.place(x=10,y=10,width=730,height=580)

        img_left=Image.open(r"facerecogsys\college_images\AdobeStock_303989091.jpeg")
        img_left=img_left.resize((720,130),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0,width=720,height=130)

        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=0,y=135,width=720,height=370)

        #=================Labels and entry================

        #attendance
        attendanceID_label=Label(left_inside_frame,text="AttendanceID:",bg="white",font=('times new roman',13,'bold'))
        attendanceID_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        attendanceID_entry=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_id,font=('times new roman',13,'bold'))        
        attendanceID_entry.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        #roll
        rollLabel=Label(left_inside_frame,text="Roll No:",bg="white",font=('times new roman',13,'bold'))
        rollLabel.grid(row=0,column=2,padx=4,pady=8)

        atten_roll=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_roll,font=('times new roman',13,'bold'))        
        atten_roll.grid(row=0,column=3,pady=8)

        #name
        nameLabel=Label(left_inside_frame,text="Name:",bg="white",font=('times new roman',13,'bold'))
        nameLabel.grid(row=1,column=0)

        atten_name=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_name,font=('times new roman',13,'bold'))
        atten_name.grid(row=1,column=1,pady=8)

        #Department
        depLabel=Label(left_inside_frame,text="Department:",bg="white",font=('times new roman',13,'bold'))
        depLabel.grid(row=1,column=2,padx=4,pady=8)

        atten_dep=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_dep,font=('times new roman',13,'bold'))
        atten_dep.grid(row=1,column=3,pady=8)

        #time
        timeLabel=Label(left_inside_frame,text="Time:",bg="white",font=('times new roman',13,'bold'))
        timeLabel.grid(row=3,column=0,padx=4,pady=8)

        atten_time=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_time,font=('times new roman',13,'bold'))
        atten_time.grid(row=3,column=1,pady=8)

        #Date
        dateLabel=Label(left_inside_frame,text="Date:",bg="white",font=('times new roman',13,'bold'))
        dateLabel.grid(row=3,column=2,padx=4,pady=8)

        atten_date=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_date,font=('times new roman',13,'bold'))
        atten_date.grid(row=3,column=3,pady=8)

        #attendance status
        statusLabel=Label(left_inside_frame,text="Attendance Status:",bg="white",font=('times new roman',13,'bold'))
        statusLabel.grid(row=5,column=0,padx=4,pady=8)

        self.atten_status=ttk.Combobox(left_inside_frame,width=20,textvariable=self.var_atten_status,font=('times new roman',13,'bold'),state="readonly")
        self.atten_status['values']=('Status','Present','Absent')
        self.atten_status.grid(row=5,column=1,pady=8)
        self.atten_status.current(0)
        
        #buttons frame
        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=300,width=715,height=35)

        import_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=17,font=('times new roman',13,'bold'),bg="blue",fg="white")
        import_btn.grid(row=0,column=0)

        export_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=17,font=('times new roman',13,'bold'),bg="blue",fg="white")
        export_btn.grid(row=0,column=1)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=17,font=('times new roman',13,'bold'),bg="blue",fg="white")
        update_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=17,font=('times new roman',13,'bold'),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)

        #right label frame
        Right_frame=LabelFrame(main_frame,bd=2,relief=RIDGE,text='Attendance Details',font=('times new roman',12,'bold'))
        Right_frame.place(x=750,y=10,width=720,height=580)

        #search system
        Search_frame=LabelFrame(Right_frame,bd=2,relief=RIDGE,text='Search System',font=('times new roman',12,'bold'))
        Search_frame.place(x=5,y=5,width=700,height=70)

        search_label=Label(Search_frame,text="Search By:",font=('times new roman',13,'bold'),bg="red",fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        self.search_combo=ttk.Combobox(Search_frame,font=('times new roman',12,'bold'),width=15,state="readonly")
        self.search_combo["values"]=("Select","Roll No.","Department")
        self.search_combo.current(0)
        self.search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        self.search_entry=ttk.Entry(Search_frame,width=15,font=('times new roman',12,'bold'))        
        self.search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        search_btn=Button(Search_frame,text="Search",width=12,command=self.my_object.search_data,font=('times new roman',12,'bold'),bg="blue",fg="white")
        search_btn.grid(row=0,column=3,padx=4)

        showAll_btn=Button(Search_frame,text="Show All",width=12, command=self.my_object.show_all,font=('times new roman',12,'bold'),bg="blue",fg="white")
        showAll_btn.grid(row=0,column=4,padx=4)
        
        table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=90,width=700,height=405)

        #==========scroll bar and table=================

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(table_frame,columns=("id","roll","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll",text="Roll No")
        self.AttendanceReportTable.heading("name",text="Student Name")
        self.AttendanceReportTable.heading("department",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance Status")

        self.AttendanceReportTable['show']='headings'

        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=150)
        self.AttendanceReportTable.column("department",width=100)
        self.AttendanceReportTable.column("time",width=100)
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendance",width=100)

        self.AttendanceReportTable.pack(fill=BOTH,expand=1)

        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)

#==================fetch data============
    
    def fetch_data(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)

    #import csv
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV Files","*.csv"),("ALL File","*.*")),parent=self.root)
        self.csv_file_path = fln
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetch_data(mydata)

    #export csv
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No data found to export",parent=self.root)
                return False
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV Files","*.csv"),("ALL File","*.*")),parent=self.root)
            with open(fln,mode="w") as myfile:
                export=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    export.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to "+os.path.basename(fln)+" successfully",parent=self.root)
        except Exception as es:
            messagebox.showerror("Error",f"Error due to :{str(es)}",parent=self.root)


    def get_cursor(self ,event=None):
        cursor_row=self.AttendanceReportTable.focus()
        contents=self.AttendanceReportTable.item(cursor_row)
        row=contents["values"]
        self.var_atten_id.set(row[0])
        self.var_roll.set(row[1])
        self.var_name.set(row[2])
        self.var_dep.set(row[3])
        self.var_time.set(row[4])
        self.var_date.set(row[5])
        self.var_atten_status.set(row[6])

    def update_data(self):
        selected = self.AttendanceReportTable.focus()
        if not selected:
            messagebox.showwarning("No selection", "Please select a record to update.", parent=self.root)
            return

        updated_row = [
            self.var_atten_id.get(),
            self.var_roll.get(),
            self.var_name.get(),
            self.var_dep.get(),
            self.var_time.get(),
            self.var_date.get(),
            self.var_atten_status.get()
        ]

        for idx, row in enumerate(mydata):
            if row[0] == updated_row[0]:  
                mydata[idx] = updated_row
                break
        else:
            messagebox.showerror("Not found", "Record with matching Attendance ID not found.", parent=self.root)
            return

        self.fetch_data(mydata)

        try:
            if hasattr(self, 'csv_file_path') and self.csv_file_path:
                with open(self.csv_file_path, mode='w') as myfile:
                    writer = csv.writer(myfile)
                    for row in mydata:
                        writer.writerow(row)
                messagebox.showinfo("Success", "Record updated and saved to CSV successfully.", parent=self.root)
            else:
                messagebox.showwarning("File Missing", "No CSV file loaded to save changes.", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Could not save to file:\n{str(e)}", parent=self.root)


    def reset_data(self):
        self.var_atten_id.set("")
        self.var_roll.set("")
        self.var_name.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_atten_status.set("")


if __name__ == "__main__":
    root = Tk()
    obj=Attendance(root)
    root.mainloop()