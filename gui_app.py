import customtkinter as ctk
import threading
from llm_client import generate_response # מייבאים את "המוח" שיצרנו קודם

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def fetch_response(user_text):
    """
    הפונקציה הזו רצה ברקע (Thread נפרד) 
    כדי לא לתקוע את הממשק הגרפי בזמן שהמודל חושב
    """
    # שולחים את הטקסט למודל ומקבלים תשובה
    answer = generate_response(user_text)
    
    # מעדכנים את המסך עם התשובה של המודל
    chat_history.insert("end", f"מודל: {answer}\n\n")
    chat_history.see("end")
    
    # מחזירים את כפתור השליחה למצב פעיל
    send_button.configure(state="normal", text="שלח")

def send_message():
    """הפונקציה שמופעלת בלחיצה על כפתור שלח"""
    user_text = entry_box.get()
    if not user_text.strip():
        return
        
    # מדפיס את מה שהמשתמש כתב
    chat_history.insert("end", f"אני: {user_text}\n\n")
    entry_box.delete(0, "end")
    chat_history.see("end")
    
    # נועל את הכפתור ומשנה את הטקסט כדי שהמשתמש ידע שהבקשה נשלחה
    send_button.configure(state="disabled", text="חושב...")
    
    # הפעלת הבקשה ב-Thread נפרד (דרישה הנדסית קריטית ל-GUI!)
    threading.Thread(target=fetch_response, args=(user_text,), daemon=True).start()

# הגדרות החלון
app = ctk.CTk()
app.geometry("600x700")
app.title("הצ'אט המקומי שלי - גרסה מלאה")

chat_history = ctk.CTkTextbox(app, width=550, height=500, font=("Arial", 16))
chat_history.pack(pady=20)
# שימי לב: מכיוון שהמודל קטן מאוד (0.5b), מומלץ לכתוב לו באנגלית
chat_history.insert("end", "ברוכים הבאים! האפליקציה מחוברת למודל. (מומלץ לכתוב באנגלית)\n\n")

entry_box = ctk.CTkEntry(app, placeholder_text="Type your message here...", width=450, height=40)
entry_box.pack(side="left", padx=(25, 10), pady=20)

send_button = ctk.CTkButton(app, text="שלח", width=80, height=40, command=send_message)
send_button.pack(side="left", pady=20)

app.mainloop()