import gradio as gr
import pandas as pd
import os
import shutil
from datetime import datetime

# Setup
os.makedirs("complaint_photos", exist_ok=True)
CSV_FILE = "chikmagalur_complaints.csv"
if not os.path.exists(CSV_FILE):
    pd.DataFrame(columns=["ID","Name","Phone","Category","Description","Location","Department","Photo","Status","Date","Admin_Remark"]).to_csv(CSV_FILE, index=False)

# 15 Problems
PROBLEMS = [
    "1. Road Potholes",
    "2. Street Light Issues",
    "3. Drinking Water Problems",
    "4. Garbage Collection",
    "5. Drainage Problems",
    "6. Water Logging",
    "7. Public Toilet Issues",
    "8. Stray Dog Issues",
    "9. Road Cleaning",
    "10. Park Maintenance",
    "11. Traffic Problems",
    "12. Water Leakage",
    "13. Illegal Garbage Dumping",
    "14. Public Property Damage",
    "15. Mosquito and Sanitation Issues"
]

# Departments - Chikmagalur District
DEPT_MAP = {
    "1. Road Potholes": "PWD Chikmagalur / CMC Engineering Dept",
    "2. Street Light Issues": "Chikmagalur City Municipal Council (CMC) - Electrical Dept",
    "3. Drinking Water Problems": "Karnataka Urban Water Supply Board - Chikmagalur",
    "4. Garbage Collection": "CMC Chikmagalur - Solid Waste Management Dept",
    "5. Drainage Problems": "CMC Chikmagalur - Drainage Dept",
    "6. Water Logging": "CMC Chikmagalur - Drainage / Disaster Dept",
    "7. Public Toilet Issues": "CMC Chikmagalur - Health & Sanitation Dept",
    "8. Stray Dog Issues": "CMC Chikmagalur - Animal Control / Veterinary Dept",
    "9. Road Cleaning": "CMC Chikmagalur - Sanitation Dept",
    "10. Park Maintenance": "CMC Chikmagalur - Horticulture / Parks Dept",
    "11. Traffic Problems": "Chikmagalur Town Traffic Police",
    "12. Water Leakage": "Karnataka Urban Water Supply Board - Chikmagalur",
    "13. Illegal Garbage Dumping": "CMC Chikmagalur - Solid Waste + Police",
    "14. Public Property Damage": "Chikmagalur District Administration / Police",
    "15. Mosquito and Sanitation Issues": "District Health Dept Chikmagalur - Malaria Control"
}

# Locations - Chikmagalur, Karnataka
LOCATIONS = [
    "M G Road, Chikmagalur",
    "Azad Park Road, Chikmagalur",
    "Hiremagalur, Chikmagalur",
    "Belur Road, Chikmagalur",
    "Kadur Road, Chikmagalur",
    "B M Road, Chikmagalur",
    "Basavanahalli Road, Chikmagalur",
    "Jyothi Nagar, Chikmagalur",
    "Gandhi Nagar, Chikmagalur",
    "Kuvempu Nagar, Chikmagalur",
    "Ratnagiri Road, Chikmagalur",
    "Vidyanagar, Chikmagalur",
    "Kote, Chikmagalur",
    "Mallandur Road, Chikmagalur",
    "Aldur Road, Chikmagalur",
    "Koppa Road, Chikmagalur",
    "Tarikere Road, Chikmagalur",
    "District Court Road, Chikmagalur",
    "Bus Stand Area, Chikmagalur",
    "Other - Type in Description"
]

# Sample Photos for each problem
SAMPLE_PHOTOS = {
    "1. Road Potholes": "https://images.unsplash.com/photo-1545558014-8692077e9b5c?w=600",
    "2. Street Light Issues": "https://images.unsplash.com/photo-1519501025264-65ba15a82390?w=600",
    "3. Drinking Water Problems": "https://images.unsplash.com/photo-1541252260730-0412e8e2108e?w=600",
    "4. Garbage Collection": "https://images.unsplash.com/photo-1611284446314-60a58ac0deb9?w=600",
    "5. Drainage Problems": "https://images.unsplash.com/photo-1585704032915-c3400ca199e7?w=600",
    "6. Water Logging": "https://images.unsplash.com/photo-1547683905-f686c993aae5?w=600",
    "7. Public Toilet Issues": "https://images.unsplash.com/photo-1584622650111-993a426fbf0a?w=600",
    "8. Stray Dog Issues": "https://images.unsplash.com/photo-1548199973-03cce0bbc87b?w=600",
    "9. Road Cleaning": "https://images.unsplash.com/photo-1558410781-d9192e5b6a58?w=600",
    "10. Park Maintenance": "https://images.unsplash.com/photo-1519331379826-f10be5486c6f?w=600",
    "11. Traffic Problems": "https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=600",
    "12. Water Leakage": "https://images.unsplash.com/photo-1585704032915-c3400ca199e7?w=600",
    "13. Illegal Garbage Dumping": "https://images.unsplash.com/photo-1604187351574-c75ca79f5807?w=600",
    "14. Public Property Damage": "https://images.unsplash.com/photo-1519501025264-65ba15a82390?w=600",
    "15. Mosquito and Sanitation Issues": "https://images.unsplash.com/photo-1587334274328-64186a80aeee?w=600"
}

def show_sample_photo(category):
    return SAMPLE_PHOTOS.get(category, None)

def submit_complaint(name, phone, category, description, photo, location):
    if not name or not category or not description:
        return "Please fill Name, Category and Description", None
    df = pd.read_csv(CSV_FILE)
    new_id = f"CKM{1001 + len(df)}"
    dept = DEPT_MAP.get(category, "CMC Chikmagalur")
    photo_path = ""
    if photo is not None:
        photo_path = f"complaint_photos/{new_id}.jpg"
        shutil.copy(photo, photo_path)
    new_row = {"ID": new_id, "Name": name, "Phone": phone, "Category": category, "Description": description, "Location": location, "Department": dept, "Photo": photo_path, "Status": "Received - Pending", "Date": datetime.now().strftime("%d-%m-%Y %H:%M"), "Admin_Remark": "Complaint received by Admin"}
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    return f"COMPLAINT SUBMITTED!\n\nID: {new_id}\nName: {name}\nCategory: {category}\nLocation: {location}\nSent To: {dept}\nStatus: Received - Pending\n\nNOTE YOUR ID: {new_id}", photo_path

def check_status(complaint_id):
    if not complaint_id or not complaint_id.strip():
        return "Please enter ID like CKM1001"
    df = pd.read_csv(CSV_FILE)
    row = df[df["ID"] == complaint_id.strip().upper()]
    if row.empty:
        return "ID Not Found. Example: CKM1001"
    r = row.iloc[0]
    return f"STATUS\n\nID: {r['ID']}\nCategory: {r['Category']}\nLocation: {r['Location']}\nDepartment: {r['Department']}\nStatus: {r['Status']}\nAdmin Remark: {r['Admin_Remark']}\nDate: {r['Date']}\nProblem: {r['Description']}"

def admin_view_all():
    df = pd.read_csv(CSV_FILE)
    if df.empty:
        return pd.DataFrame([{"ID":"No complaints yet","Name":"","Category":"","Location":"","Department":"","Status":"","Date":""}])
    return df[["ID","Name","Category","Location","Department","Status","Date"]]

def admin_update(complaint_id, new_status, remark):
    if not complaint_id or not complaint_id.strip():
        return "Please type Complaint ID like CKM1004"
    df = pd.read_csv(CSV_FILE)
    idx = df[df["ID"] == complaint_id.strip().upper()].index
    if len(idx) == 0:
        return "ID Not Found - Check ID"
    df.loc[idx, "Status"] = new_status
    df.loc[idx, "Admin_Remark"] = remark
    df.to_csv(CSV_FILE, index=False)
    return f"Updated {complaint_id.strip().upper()} to: {new_status}"

with gr.Blocks(title="Chikmagalur Public Grievance System") as app:
    gr.Markdown("# Chikmagalur Public Grievance & Civic Issue Reporting System")
    gr.Markdown("**For Public People of Chikmagalur District, Karnataka**")
    gr.Markdown("### FLOWCHART")
    gr.Markdown("**1. User Login ⬇️ 2. Problem Category ⬇️ 3. Enter Problem Description ⬇️ 4. Upload Problem Photo ⬇️ 5. Add Location ⬇️ 6. Submit Complaint ⬇️ 7. Admin Receives Complaint ⬇️ 8. Admin Takes Action ⬇️ 9. Update Complaint Status ⬇️ 10. User Checks Status**")
    with gr.Tab("1. File New Complaint"):
        name = gr.Textbox(label="1. User Login - Your Full Name")
        phone = gr.Textbox(label="Phone Number")
        category = gr.Dropdown(PROBLEMS, label="2. Problem Category - Select Your Problem")
        sample_img = gr.Image(label="Sample Photo - Example of This Problem")
        category.change(show_sample_photo, inputs=category, outputs=sample_img)
        desc = gr.Textbox(label="3. Enter Problem Description", lines=4, placeholder="Example: Big pothole near MG Road...")
        photo = gr.Image(type="filepath", label="4. Upload YOUR Problem Photo")
        location = gr.Dropdown(LOCATIONS, label="5. Add Location - Chikmagalur Area")
        submit_btn = gr.Button("6. Submit Complaint", variant="primary")
        out = gr.Textbox(label="Your Complaint Receipt", lines=10)
        out_img = gr.Image(label="Your Uploaded Photo")
        submit_btn.click(submit_complaint, inputs=[name, phone, category, desc, photo, location], outputs=[out, out_img])
    with gr.Tab("2. Check Complaint Status"):
        cid = gr.Textbox(label="Enter Complaint ID - Example: CKM1001")
        check_btn = gr.Button("10. Check Status", variant="primary")
        status_out = gr.Textbox(label="Status Result", lines=10)
        check_btn.click(check_status, inputs=cid, outputs=status_out)
    with gr.Tab("3. Admin Panel"):
        gr.Markdown("**7. Admin Receives Complaint | 8. Admin Takes Action | 9. Update Complaint Status**")
        gr.Markdown("**Admin Login: admin / admin123**")
        view_btn = gr.Button("View All Complaints")
        admin_table = gr.Dataframe(label="All Complaints - Sent to Related Department")
        view_btn.click(admin_view_all, outputs=admin_table)
        up_id = gr.Textbox(label="Complaint ID - Example CKM1004")
        up_status = gr.Dropdown(["Received - Pending", "In Progress - Work Started", "Resolved - Work Completed", "Rejected"], label="9. Update Complaint Status")
        up_remark = gr.Textbox(label="8. Admin Remark / Action Taken")
        update_btn = gr.Button("Update Status", variant="primary")
        update_out = gr.Textbox(label="Update Result")
        update_btn.click(admin_update, inputs=[up_id, up_status, up_remark], outputs=update_out)

app.launch()
