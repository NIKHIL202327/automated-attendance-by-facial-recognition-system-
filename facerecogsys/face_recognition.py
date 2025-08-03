from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from datetime import datetime
import mysql.connector
import cv2
import torch
import numpy as np
from time import strftime
from facenet_pytorch import MTCNN, InceptionResnetV1
from sklearn.metrics.pairwise import cosine_similarity
from PIL import Image as PILImage

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(self.root, text="FACE RECOGNITION", font=('times new roman', 35, 'bold'), bg='white', fg='darkgreen')
        title_lbl.place(x=0, y=0, width=1530, height=45)

        img_top = Image.open("facerecogsys/college_images/face_detector1.jpg").resize((650, 700), Image.Resampling.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl = Label(self.root, image=self.photoimg_top)
        f_lbl.place(x=0, y=55, width=650, height=700)

        img_btm = Image.open("facerecogsys/college_images/facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-large.jpg").resize((950, 700), Image.Resampling.LANCZOS)
        self.photoimg_btm = ImageTk.PhotoImage(img_btm)
        f_lbl = Label(self.root, image=self.photoimg_btm)
        f_lbl.place(x=650, y=55, width=950, height=700)

        b1_1 = Button(f_lbl, text='Face Recognition', command=self.face_recog, cursor='hand2', font=('times new roman', 18, 'bold'), bg='green', fg='white')
        b1_1.place(x=365, y=620, width=200, height=40)

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.mtcnn = MTCNN(keep_all=True, device=self.device)
        self.model = InceptionResnetV1(pretrained='vggface2').eval().to(self.device)

        data = np.load("facerecogsys/face_embeddings.npz")
        self.known_embeddings = data['embeddings']
        self.known_labels = data['labels']

    def mark_attendance(self, i, r, n, d):
        file_path = "facerecogsys/attendance.csv"
        with open(file_path, "a+", encoding="utf-8") as f:
            f.seek(0)
            myDataList = f.readlines()
            name_list = [line.split(",")[0] for line in myDataList if line.strip() != ""]

            if i not in name_list:
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.write(f"{i},{r},{n},{d},{dtString},{d1},Present\n")

    def face_recog(self):
        cap = cv2.VideoCapture(0)
        #address="http://10.20.202.65:8080//video"
        #cap.open(address)
        threshold = 0.6

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img_pil = PILImage.fromarray(img_rgb)

            faces = self.mtcnn(img_pil)
            boxes, _ = self.mtcnn.detect(img_pil)

            if faces is not None and boxes is not None:
                for i, (face, box) in enumerate(zip(faces, boxes)):
                    with torch.no_grad():
                        emb = self.model(face.unsqueeze(0).to(self.device)).cpu().numpy()

                    sims = cosine_similarity(emb, self.known_embeddings)[0]
                    best_idx = np.argmax(sims)
                    best_score = sims[best_idx]

                    if best_score >= threshold:
                        student_id = int(self.known_labels[best_idx])

                        conn = mysql.connector.connect(
                            host="localhost", username="root", password="your_password", database="face_recognizer"
                        )
                        cursor = conn.cursor()

                        cursor.execute(f"SELECT Name FROM student WHERE Student_id='{student_id}'")
                        n = cursor.fetchone()
                        cursor.execute(f"SELECT Roll FROM student WHERE Student_id='{student_id}'")
                        r = cursor.fetchone()
                        cursor.execute(f"SELECT Department FROM student WHERE Student_id='{student_id}'")
                        d = cursor.fetchone()
                        cursor.execute(f"SELECT Student_id FROM student WHERE Student_id='{student_id}'")
                        i_ = cursor.fetchone()
                        conn.close()

                        if n and r and d and i_:
                            n, r, d, i_ = n[0], r[0], d[0], i_[0]

                            x1, y1, x2, y2 = [int(coord) for coord in box]
                            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                            cv2.putText(frame, f"ID: {i_}", (x1, y1 - 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                            cv2.putText(frame, f"Roll: {r}", (x1, y1 - 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                            cv2.putText(frame, f"Name: {n}", (x1, y1 - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                            cv2.putText(frame, f"Dept: {d}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                            self.mark_attendance(i_, r, n, d)
                    else:
                        if box is not None:
                            x1, y1, x2, y2 = [int(coord) for coord in box]
                            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                            cv2.putText(frame, "Unknown", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            else:
                cv2.putText(frame, "No face detected", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            cv2.imshow("Face Recognition", frame)
            if cv2.waitKey(1) == 13:
                break

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
