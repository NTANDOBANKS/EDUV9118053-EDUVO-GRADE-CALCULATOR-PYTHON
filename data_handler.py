import csv
import os

CSV_FILE = "module_assessment_grades 1 (2).csv"

def load_and_validate_data():
    """
    Reads student records from your official Eduvos CSV file,
    handles empty/missing marks, and structures them into a list of dictionaries.
    """
    student_records = []
    
    if not os.path.exists(CSV_FILE):
        return student_records

    try:
        with open(CSV_FILE, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row_number, row in enumerate(reader, start=2):
                try:
                    quiz = float(row.get('Quiz', 0.0)) if row.get('Quiz') else 0.0
                    project = float(row.get('Project', 0.0)) if row.get('Project') else 0.0
                    final_exam = float(row.get('Final Exam', 0.0)) if row.get('Final Exam') else 0.0
                    practical = float(row.get('Practical', 0.0)) if row.get('Practical') else 0.0
                    
                    quiz = max(0.0, min(100.0, quiz))
                    project = max(0.0, min(100.0, project))
                    final_exam = max(0.0, min(100.0, final_exam))
                    practical = max(0.0, min(100.0, practical))
                    
                    overall_grade = round((quiz * 0.10) + (project * 0.20) + (final_exam * 0.50) + (practical * 0.20), 1)
                    
                    record = {
                        "Student ID": row.get("Student ID", "Unknown").strip(),
                        "First Name": row.get("First Name", "Unknown").strip(),
                        "Last Name": row.get("Last Name", "Unknown").strip(),
                        "Module Name": row.get("Module Name", "Unknown").strip(),
                        "Quiz": quiz,
                        "Project": project,
                        "Final Exam": final_exam,
                        "Practical": practical,
                        "Overall Grade": overall_grade
                    }
                    student_records.append(record)
                    
                except ValueError:
                    print(f"Warning: Skipping invalid line at row {row_number}")
                    continue
                    
    except Exception as e:
        print(f"Error loading data file: {e}")
        
    return student_records

def save_all_records(records_list):
    """
    Saves the list of student records back to your CSV dataset cleanly.
    """
    fieldnames = ["Student ID", "First Name", "Last Name", "Module Name", "Quiz", "Project", "Final Exam", "Practical", "Overall Grade"]
    try:
        with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for record in records_list:
                writer.writerow(record)
    except Exception as e:
        print(f"Error saving data file: {e}")