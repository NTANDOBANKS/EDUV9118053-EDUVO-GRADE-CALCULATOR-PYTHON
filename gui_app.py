import tkinter as tk
from tkinter import ttk, messagebox
import data_handler as dh

class GradeCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Eduvos Student Grade Calculator")
        self.root.geometry("450x520")
        self.root.configure(bg="#F2F4F7")
        
        self.root.lift()                 
        self.root.attributes('-topmost', True) 
        
        tk.Label(
            self.root, text="🎓 Eduvos Student Grade Calculator\n(2026 Final Project 2)", 
            font=("Arial", 14, "bold"), fg="#1A365D", bg="#F2F4F7"
        ).pack(pady=25)
        
        tk.Label(
            self.root, text="Manage Student Marks Easily", 
            font=("Arial", 11, "italic"), fg="#4A5568", bg="#F2F4F7"
        ).pack(pady=5)
        
        tk.Button(
            self.root, text="Capture Student Marks", font=("Arial", 11, "bold"),
            bg="#008000", fg="white", width=25, pady=8, command=self.open_capture_window
        ).pack(pady=10)
        
        tk.Button(
            self.root, text="View / Delete Records", font=("Arial", 11, "bold"),
            bg="#ADD8E6", fg="black", width=25, pady=8, command=self.open_view_window
        ).pack(pady=10)
        
        tk.Button(
            self.root, text="Search / Update Records", font=("Arial", 11, "bold"),
            bg="#FFA500", fg="black", width=25, pady=8, command=self.open_search_window
        ).pack(pady=10)
        
        tk.Button(
            self.root, text="Close Application", font=("Arial", 11, "bold"),
            bg="#FF0000", fg="white", width=25, pady=8, command=self.root.destroy
        ).pack(pady=15)

    def open_capture_window(self):
        cap_win = tk.Toplevel(self.root)
        cap_win.title("Capture Student Marks")
        cap_win.geometry("420x500")
        cap_win.configure(padx=20, pady=20)
        
        fields = ["Student ID:", "First Name:", "Last Name:", "Module Name:", "Quiz:", "Project:", "Final Exam:", "Practical:"]
        entries = {}
        
        for idx, field in enumerate(fields):
            tk.Label(cap_win, text=field, font=("Arial", 10, "bold")).grid(row=idx, column=0, sticky="w", pady=6)
            if field == "Module Name:":
                entries[field] = ttk.Combobox(cap_win, values=["C++ Programming", "Database Systems", "Python Development"], width=22)
                entries[field].current(0)
                entries[field].grid(row=idx, column=1, pady=6)
            else:
                entry = tk.Entry(cap_win, width=25)
                entry.grid(row=idx, column=1, pady=6)
                entries[field] = entry
                
        status_lbl = tk.Label(cap_win, text="", font=("Arial", 10, "bold"), fg="blue")
        status_lbl.grid(row=8, column=0, columnspan=2, pady=15)
        
        def save_action():
            try:
                q = float(entries["Quiz:"].get() or 0.0)
                p = float(entries["Project:"].get() or 0.0)
                e = float(entries["Final Exam:"].get() or 0.0)
                pr = float(entries["Practical:"].get() or 0.0)
                
                final_score = round((q * 0.10) + (p * 0.20) + (e * 0.50) + (pr * 0.20), 1)
                
                new_record = {
                    "Student ID": entries["Student ID:"].get().strip(),
                    "First Name": entries["First Name:"].get().strip(),
                    "Last Name": entries["Last Name:"].get().strip(),
                    "Module Name": entries["Module Name:"].get(),
                    "Quiz": q, "Project": p, "Final Exam": e, "Practical": pr,
                    "Overall Grade": final_score
                }
                
                records = dh.load_and_validate_data()
                records.append(new_record)
                dh.save_all_records(records)
                status_lbl.config(text=f"Saved. Overall Grade : {final_score}", fg="blue")
            except ValueError:
                messagebox.showerror("Input Error", "Please ensure mark fields contain valid numeric entries.")
                
        tk.Button(cap_win, text="Save", bg="#E1E1E1", width=15, command=save_action).grid(row=9, column=0, columnspan=2, pady=10)

    def open_view_window(self):
        view_win = tk.Toplevel(self.root)
        view_win.title("View / Delete Students")
        view_win.geometry("920x420")
        
        cols = ("Student ID", "First Name", "Last Name", "Module Name", "Quiz", "Project", "Final Exam", "Practical", "Overall Grade")
        tree = ttk.Treeview(view_win, columns=cols, show="headings")
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=100, anchor="center")
            
        tree.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        def refresh_table():
            tree.delete(*tree.get_children())
            for item in dh.load_and_validate_data():
                tree.insert("", "end", values=(
                    item["Student ID"], item["First Name"], item["Last Name"], 
                    item["Module Name"], item["Quiz"], item["Project"], 
                    item["Final Exam"], item["Practical"], item["Overall Grade"]
                ))
                
        refresh_table()
        
        def delete_action():
            selected = tree.selection()
            if not selected:
                return
            student_id = str(tree.item(selected[0])['values'][0])
            all_records = dh.load_and_validate_data()
            filtered_records = [r for r in all_records if str(r["Student ID"]) != student_id]
            dh.save_all_records(filtered_records)
            refresh_table()
            
        tk.Button(view_win, text="Delete", bg="#FFC0CB", pady=4, command=delete_action).pack(anchor="e", padx=15, pady=10)

    def open_search_window(self):
        search_win = tk.Toplevel(self.root)
        search_win.title("Search & Update Marks")
        search_win.geometry("920x450")
        
        top_frame = tk.Frame(search_win)
        top_frame.pack(fill="x", padx=15, pady=10)
        
        tk.Label(top_frame, text="Search by Student ID:", font=("Arial", 10, "bold")).pack(side="left", padx=5)
        search_entry = tk.Entry(top_frame, width=20)
        search_entry.pack(side="left", padx=5)
        
        cols = ("Student ID", "First Name", "Last Name", "Module Name", "Quiz", "Project", "Final Exam", "Practical", "Overall Grade")
        tree = ttk.Treeview(search_win, columns=cols, show="headings", height=5)
        for c in cols:
            tree.heading(c, text=c)
            tree.column(c, width=100, anchor="center")
        tree.pack(fill="x", padx=15, pady=10)
        
        bot_frame = tk.Frame(search_win)
        bot_frame.pack(fill="x", padx=15, pady=10)
        
        tk.Label(bot_frame, text="Select Assessment:").grid(row=0, column=0, sticky="w", pady=5)
        assess_combo = ttk.Combobox(bot_frame, values=["Quiz", "Project", "Final Exam", "Practical"])
        assess_combo.current(0)
        assess_combo.grid(row=0, column=1, pady=5, padx=5)
        
        tk.Label(bot_frame, text="New Mark:").grid(row=1, column=0, sticky="w", pady=5)
        new_mark_entry = tk.Entry(bot_frame)
        new_mark_entry.grid(row=1, column=1, pady=5, padx=5)
        
        def search_action():
            target = search_entry.get().strip()
            tree.delete(*tree.get_children())
            found = False
            for r in dh.load_and_validate_data():
                if str(r["Student ID"]) == target:
                    tree.insert("", "end", values=(
                        r["Student ID"], r["First Name"], r["Last Name"], 
                        r["Module Name"], r["Quiz"], r["Project"], 
                        r["Final Exam"], r["Practical"], r["Overall Grade"]
                    ))
                    found = True
            if not found:
                messagebox.showinfo("Not Found", "Student not found")
                
        tk.Button(top_frame, text="Search", command=search_action).pack(side="left", padx=10)
        
        def update_action():
            target = search_entry.get().strip()
            field_to_update = assess_combo.get()
            try:
                new_val = float(new_mark_entry.get())
                records = dh.load_and_validate_data()
                updated = False
                for r in records:
                    if str(r["Student ID"]) == target:
                        r[field_to_update] = new_val
                        r["Overall Grade"] = round((r["Quiz"] * 0.10) + (r["Project"] * 0.20) + (r["Final Exam"] * 0.50) + (r["Practical"] * 0.20), 1)
                        updated = True
                if updated:
                    dh.save_all_records(records)
                    search_action()
                    messagebox.showinfo("Success", f"{field_to_update} updated successfully")
            except ValueError:
                messagebox.showerror("Error", "Please input a valid numeric mark.")
                
        tk.Button(search_win, text="Update Mark", bg="#E1E1E1", command=update_action).pack(anchor="w", padx=15, pady=5)