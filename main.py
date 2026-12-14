import customtkinter as ctk
import json
import os
import uuid
from tkinter import messagebox

# -------------------- Configuration --------------------
APP_TITLE = "Resume Matcher"
DATA_FILE = "data.json"

ctk.set_appearance_mode("light")       # "light", "dark", or "system"
ctk.set_default_color_theme("blue")

COLORS = {
    "app_bg": "#F4F6FA",
    "sidebar": "#17243A",
    "sidebar_muted": "#AAB6C8",
    "sidebar_active": "#263B5B",
    "primary": "#356AE6",
    "primary_hover": "#2858C8",
    "text": "#17243A",
    "muted": "#718096",
    "card": "#FFFFFF",
    "border": "#E5EAF2",
    "soft_blue": "#EEF3FF",
    "soft_green": "#EAF8F0",
    "green": "#23945B",
    "track": "#E9EEF6",
}


# -------------------- Data helpers --------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"jobs": []}

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict) or not isinstance(data.get("jobs"), list):
            raise ValueError("ساختار فایل JSON معتبر نیست.")
        return data
    except (json.JSONDecodeError, OSError, ValueError) as error:
        messagebox.showwarning(
            "مشکل در فایل داده",
            f"فایل {DATA_FILE} قابل خواندن نیست.\n{error}\n\nیک فایل داده خالی ساخته می‌شود."
        )
        return {"jobs": []}


def save_data(data):
    temp_file = DATA_FILE + ".tmp"
    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    os.replace(temp_file, DATA_FILE)


def make_id():
    return str(uuid.uuid4())


# -------------------- Main application --------------------
class ResumeMatcherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(APP_TITLE)
        self.geometry("1240x820")
        self.minsize(1050, 700)
        self.configure(fg_color=COLORS["app_bg"])

        self.data = load_data()
        self.current_page = "jobs"
        self.score_vars = {}
        self.score_value_labels = {}
        self.criteria_container = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_workspace()
        self.show_page("jobs")

    # -------------------- Base layout --------------------
    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self, width=238, corner_radius=0, fg_color=COLORS["sidebar"]
        )
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.sidebar.grid_rowconfigure(5, weight=1)

        brand = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        brand.pack(fill="x", padx=22, pady=(30, 36))

        ctk.CTkLabel(
            brand, text="RM", width=42, height=42, corner_radius=13,
            fg_color=COLORS["primary"], text_color="white",
            font=ctk.CTkFont(size=17, weight="bold")
        ).pack(side="left")

        brand_text = ctk.CTkFrame(brand, fg_color="transparent")
        brand_text.pack(side="left", padx=11)
        ctk.CTkLabel(
            brand_text, text="Resume Matcher",
            text_color="white", font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w")
        ctk.CTkLabel(
            brand_text, text="CANDIDATE MANAGEMENT",
            text_color=COLORS["sidebar_muted"],
            font=ctk.CTkFont(size=9, weight="bold")
        ).pack(anchor="w", pady=(3, 0))

        ctk.CTkLabel(
            self.sidebar, text="WORKSPACE",
            text_color="#8190A7", font=ctk.CTkFont(size=10, weight="bold")
        ).pack(anchor="w", padx=25, pady=(0, 10))

        self.jobs_nav = self._nav_button("▤", "Jobs", "jobs")
        self.jobs_nav.pack(fill="x", padx=13, pady=4)

        self.resume_nav = self._nav_button("＋", "Resume Submissions", "resume")
        self.resume_nav.pack(fill="x", padx=13, pady=4)

        footer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=22, pady=22)
        ctk.CTkLabel(
            footer, text="LOCAL JSON STORAGE",
            text_color="#8190A7", font=ctk.CTkFont(size=9, weight="bold")
        ).pack(anchor="w")
        ctk.CTkLabel(
            footer, text="Data is stored locally on your system.",
            text_color=COLORS["sidebar_muted"],
            font=ctk.CTkFont(size=10)
        ).pack(anchor="w", pady=(5, 0))

    def _nav_button(self, icon, label, page):
        return ctk.CTkButton(
            self.sidebar,
            text=f"  {icon}     {label}",
            anchor="w",
            height=46,
            corner_radius=10,
            fg_color="transparent",
            hover_color=COLORS["sidebar_active"],
            text_color="#DCE5F2",
            font=ctk.CTkFont(size=13, weight="normal"),
            command=lambda: self.show_page(page)
        )

    def _build_workspace(self):
        self.workspace = ctk.CTkFrame(self, fg_color=COLORS["app_bg"], corner_radius=0)
        self.workspace.grid(row=0, column=1, sticky="nsew")
        self.workspace.grid_rowconfigure(1, weight=1)
        self.workspace.grid_columnconfigure(0, weight=1)

        self.topbar = ctk.CTkFrame(self.workspace, fg_color="transparent", height=82)
        self.topbar.grid(row=0, column=0, sticky="ew", padx=34, pady=(22, 8))
        self.topbar.grid_columnconfigure(0, weight=1)

        self.page_title = ctk.CTkLabel(
            self.topbar, text="", text_color=COLORS["text"],
            font=ctk.CTkFont(size=25, weight="bold")
        )
        self.page_title.grid(row=0, column=0, sticky="w")

        self.page_subtitle = ctk.CTkLabel(
            self.topbar, text="", text_color=COLORS["muted"],
            font=ctk.CTkFont(size=12)
        )
        self.page_subtitle.grid(row=1, column=0, sticky="w", pady=(4, 0))

        self.page_area = ctk.CTkFrame(self.workspace, fg_color="transparent")
        self.page_area.grid(row=1, column=0, sticky="nsew", padx=34, pady=(8, 28))
        self.page_area.grid_columnconfigure(0, weight=1)
        self.page_area.grid_rowconfigure(0, weight=1)

    def show_page(self, page):
        self.current_page = page
        self.jobs_nav.configure(
            fg_color=COLORS["sidebar_active"] if page == "jobs" else "transparent",
            font=ctk.CTkFont(size=13, weight="bold" if page == "jobs" else "normal")
        )
        self.resume_nav.configure(
            fg_color=COLORS["sidebar_active"] if page == "resume" else "transparent",
            font=ctk.CTkFont(size=13, weight="bold" if page == "resume" else "normal")
        )

        for child in self.page_area.winfo_children():
            child.destroy()

        if page == "jobs":
            self.page_title.configure(text="Jobs")
            self.page_subtitle.configure(text="Create new job postings and manage submitted applications.")
            self._build_jobs_page()
        else:
            self.page_title.configure(text="Resume")
            self.page_subtitle.configure(text="Enter candidate information and specify match levels for each criterion.")
            self._build_resume_page()

    # -------------------- Reusable UI components --------------------
    def _card(self, parent, title=None, subtitle=None):
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["card"], corner_radius=16,
            border_width=1, border_color=COLORS["border"]
        )
        if title:
            heading = ctk.CTkFrame(card, fg_color="transparent")
            heading.pack(fill="x", padx=22, pady=(19, 0))
            ctk.CTkLabel(
                heading, text=title, text_color=COLORS["text"],
                font=ctk.CTkFont(size=15, weight="bold")
            ).pack(anchor="w")
            if subtitle:
                ctk.CTkLabel(
                    heading, text=subtitle, text_color=COLORS["muted"],
                    font=ctk.CTkFont(size=11)
                ).pack(anchor="w", pady=(4, 0))
        return card

    def _field_label(self, parent, text, required=False):
        suffix = "  *" if required else ""
        ctk.CTkLabel(
            parent, text=text + suffix, text_color="#46546A",
            font=ctk.CTkFont(size=11, weight="bold")
        ).pack(anchor="w", pady=(12, 6))

    def _entry(self, parent, placeholder="", height=40):
        widget = ctk.CTkEntry(
            parent, height=height, corner_radius=9,
            border_color=COLORS["border"], fg_color="#FBFCFE",
            placeholder_text=placeholder,
            text_color=COLORS["text"],
            font=ctk.CTkFont(size=12)
        )
        widget.pack(fill="x")
        return widget

    def _text_area(self, parent, placeholder="", height=110):
        widget = ctk.CTkTextbox(
            parent, height=height, corner_radius=9,
            border_width=1, border_color=COLORS["border"],
            fg_color="#FBFCFE", text_color=COLORS["text"],
            font=ctk.CTkFont(size=12), wrap="word"
        )
        widget.pack(fill="x")
        widget.insert("1.0", "")
        widget.configure(placeholder_text=placeholder)
        return widget

    def _primary_button(self, parent, text, command):
        return ctk.CTkButton(
            parent, text=text, command=command, height=43,
            corner_radius=10, fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            font=ctk.CTkFont(size=12, weight="bold")
        )

    # -------------------- Jobs page --------------------
    def _build_jobs_page(self):
        container = ctk.CTkScrollableFrame(
            self.page_area, fg_color="transparent", corner_radius=0
        )
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_columnconfigure(0, weight=1)

        stats = ctk.CTkFrame(container, fg_color="transparent")
        stats.pack(fill="x", pady=(0, 18))
        stats.grid_columnconfigure((0, 1), weight=1)

        jobs_count = len(self.data["jobs"])
        candidates_count = sum(len(job.get("candidates", [])) for job in self.data["jobs"])
        self._stat_card(stats, "Job Postings", str(jobs_count), "Job Positions", 0)
        self._stat_card(stats, "Submitted Resumes", str(candidates_count), "Registered Candidates", 1)

        form = self._card(
            container, "Create New Job Posting",
            "Enter the title, description, and evaluation criteria for the job position."
        )
        form.pack(fill="x", pady=(0, 18))
        body = ctk.CTkFrame(form, fg_color="transparent")
        body.pack(fill="x", padx=22, pady=(12, 22))
        body.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(body, text="Job Title", text_color="#46546A",
                     font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=0, sticky="w", pady=(0, 7))
        ctk.CTkLabel(body, text="Evaluation Criteria", text_color="#46546A",
                     font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=1, sticky="w", pady=(0, 7))

        self.job_title_entry = ctk.CTkEntry(
            body, height=41, corner_radius=9, border_color=COLORS["border"],
            fg_color="#FBFCFE", placeholder_text="e.g., Python Backend Developer"
        )
        self.job_title_entry.grid(row=1, column=0, sticky="ew", padx=(0, 12))

        self.criteria_entry = ctk.CTkEntry(
            body, height=41, corner_radius=9, border_color=COLORS["border"],
            fg_color="#FBFCFE", placeholder_text="Python, Django, SQL, Communication"
        )
        self.criteria_entry.grid(row=1, column=1, sticky="ew", padx=(12, 0))

        ctk.CTkLabel(body, text="Job Description", text_color="#46546A",
                     font=ctk.CTkFont(size=11, weight="bold")).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(16, 7)
        )
        self.job_description_text = ctk.CTkTextbox(
            body, height=105, corner_radius=9, border_width=1,
            border_color=COLORS["border"], fg_color="#FBFCFE",
            font=ctk.CTkFont(size=12), wrap="word"
        )
        self.job_description_text.grid(row=3, column=0, columnspan=2, sticky="ew")

        button_row = ctk.CTkFrame(body, fg_color="transparent")
        button_row.grid(row=4, column=0, columnspan=2, sticky="e", pady=(15, 0))
        self._primary_button(button_row, "＋  Save Job Posting", self.create_job).pack(side="right")

        list_card = self._card(
            container, "Job Postings",
            "By selecting each posting, you can view the criteria and the number of submitted resumes."
        )
        list_card.pack(fill="x")
        self.jobs_list_frame = ctk.CTkFrame(list_card, fg_color="transparent")
        self.jobs_list_frame.pack(fill="x", padx=18, pady=(14, 18))
        self.refresh_jobs_list()

    def _stat_card(self, parent, title, value, caption, column):
        card = ctk.CTkFrame(
            parent, fg_color=COLORS["card"], corner_radius=14,
            border_width=1, border_color=COLORS["border"]
        )
        card.grid(row=0, column=column, sticky="ew", padx=(0, 9) if column == 0 else (9, 0))
        ctk.CTkLabel(
            card, text=title, text_color=COLORS["muted"],
            font=ctk.CTkFont(size=11, weight="bold")
        ).pack(anchor="w", padx=18, pady=(15, 2))
        ctk.CTkLabel(
            card, text=value, text_color=COLORS["text"],
            font=ctk.CTkFont(size=27, weight="bold")
        ).pack(anchor="w", padx=18)
        ctk.CTkLabel(
            card, text=caption, text_color=COLORS["muted"],
            font=ctk.CTkFont(size=10)
        ).pack(anchor="w", padx=18, pady=(0, 14))

    def create_job(self):
        title = self.job_title_entry.get().strip()
        description = self.job_description_text.get("1.0", "end").strip()
        criteria_text = self.criteria_entry.get().strip()

        criteria = list(dict.fromkeys(
            item.strip() for item in criteria_text.split(",") if item.strip()
        ))

        if not title:
            messagebox.showwarning("Incomplete Information", "Please enter the job title.")
            return
        if not criteria:
            messagebox.showwarning("Incomplete Information", "Please enter at least one evaluation criterion.")
            return

        job = {
            "job_id": make_id(),
            "title": title,
            "description": description,
            "criteria": criteria,
            "candidates": []
        }
        self.data["jobs"].append(job)

        try:
            save_data(self.data)
        except OSError as error:
            self.data["jobs"].pop()
            messagebox.showerror("Error Saving", str(error))
            return

        self.job_title_entry.delete(0, "end")
        self.criteria_entry.delete(0, "end")
        self.job_description_text.delete("1.0", "end")
        self.refresh_jobs_list()
        messagebox.showinfo("Saved", "Job posting saved successfully.")

    def refresh_jobs_list(self):
        for child in self.jobs_list_frame.winfo_children():
            child.destroy()

        if not self.data["jobs"]:
            ctk.CTkLabel(
                self.jobs_list_frame, text="No job postings have been created yet.",
                text_color=COLORS["muted"], font=ctk.CTkFont(size=12)
            ).pack(pady=20)
            return

        for job in reversed(self.data["jobs"]):
            row = ctk.CTkFrame(
                self.jobs_list_frame, fg_color="#FBFCFE",
                corner_radius=11, border_width=1, border_color=COLORS["border"]
            )
            row.pack(fill="x", pady=5)
            info = ctk.CTkFrame(row, fg_color="transparent")
            info.pack(side="left", fill="both", expand=True, padx=14, pady=12)

            ctk.CTkLabel(
                info, text=job["title"], text_color=COLORS["text"],
                font=ctk.CTkFont(size=13, weight="bold")
            ).pack(anchor="w")
            candidate_count = len(job.get("candidates", []))
            criteria = "  •  ".join(job.get("criteria", []))
            ctk.CTkLabel(
                info, text=f"{candidate_count} resumes  ·  {criteria}",
                text_color=COLORS["muted"], font=ctk.CTkFont(size=10),
                wraplength=650, justify="left"
            ).pack(anchor="w", pady=(4, 0))

            ctk.CTkButton(
                row, text="view", width=82, height=32, corner_radius=8,
                fg_color=COLORS["soft_blue"], hover_color="#DFE8FF",
                text_color=COLORS["primary"],
                font=ctk.CTkFont(size=11, weight="bold"),
                command=lambda selected=job: self.show_job_details(selected)
            ).pack(side="right", padx=14)

    def show_job_details(self, job):
        criteria = "\n".join(f"• {item}" for item in job.get("criteria", []))
        messagebox.showinfo(
            job["title"],
            f"Job Description:\n{job.get('description', '') or '—'}\n\n"
            f"Evaluation Criteria:\n{criteria}\n\n"
            f"Number of Resumes: {len(job.get('candidates', []))}"
        )

    # -------------------- Resume page --------------------
    def _build_resume_page(self):
        if not self.data["jobs"]:
            empty = self._card(parent=self.page_area)
            empty.grid(row=0, column=0, sticky="new")
            ctk.CTkLabel(
                empty, text="create a job posting first.",
                text_color=COLORS["text"], font=ctk.CTkFont(size=17, weight="bold")
            ).pack(padx=25, pady=(28, 8))
            ctk.CTkLabel(
                empty, text="To submit a resume, you must first create a job posting and specify its evaluation criteria.",
                text_color=COLORS["muted"], font=ctk.CTkFont(size=12)
            ).pack(padx=25, pady=(0, 18))
            self._primary_button(
                empty, "Go to Job Postings", lambda: self.show_page("jobs")
            ).pack(padx=25, pady=(0, 28))
            return

        outer = ctk.CTkFrame(self.page_area, fg_color="transparent")
        outer.grid(row=0, column=0, sticky="nsew")
        outer.grid_columnconfigure(0, weight=1)
        outer.grid_rowconfigure(0, weight=1)

        scroll = ctk.CTkScrollableFrame(outer, fg_color="transparent", corner_radius=0)
        scroll.grid(row=0, column=0, sticky="nsew")
        scroll.grid_columnconfigure(0, weight=1)

        # Job selection
        job_card = self._card(scroll, "Job Posting", "For which job posting would you like to submit a resume?")
        job_card.pack(fill="x", pady=(0, 14))
        job_body = ctk.CTkFrame(job_card, fg_color="transparent")
        job_body.pack(fill="x", padx=22, pady=(12, 20))
        self.job_options = {job["title"]: job["job_id"] for job in self.data["jobs"]}
        self.selected_job_title = ctk.StringVar(value=self.data["jobs"][0]["title"])
        self.job_selector = ctk.CTkOptionMenu(
            job_body, values=list(self.job_options.keys()),
            variable=self.selected_job_title, height=40, corner_radius=9,
            fg_color=COLORS["primary"], button_color=COLORS["primary_hover"],
            button_hover_color="#214BAE", dropdown_fg_color="white",
            font=ctk.CTkFont(size=12),
            command=lambda _: self.update_criteria()
        )
        self.job_selector.pack(anchor="w", fill="x")

        # Personal details
        personal = self._card(scroll, "Personal Information", "Please enter the candidate's basic details.")
        personal.pack(fill="x", pady=(0, 14))
        pbody = ctk.CTkFrame(personal, fg_color="transparent")
        pbody.pack(fill="x", padx=22, pady=(8, 20))
        pbody.grid_columnconfigure((0, 1), weight=1)

        self.name_entry = self._grid_entry(pbody, "Name", "e.g., Ali Rezaei", 0, 0)
        self.email_entry = self._grid_entry(pbody, "Email", "name@example.com", 0, 1)
        self.phone_entry = self._grid_entry(pbody, "Phone Number", "09xxxxxxxxx", 1, 0)
        self.location_entry = self._grid_entry(pbody, "City / Location", "e.g., Tehran", 1, 1)

        # Professional details
        professional = self._card(scroll, "Professional Details", "Please enter the candidate's professional information.")
        professional.pack(fill="x", pady=(0, 14))
        prbody = ctk.CTkFrame(professional, fg_color="transparent")
        prbody.pack(fill="x", padx=22, pady=(8, 20))
        prbody.grid_columnconfigure((0, 1), weight=1)

        self.education_entry = self._grid_entry(prbody, "Education", "Field, Level, and University", 0, 0)
        self.experience_entry = self._grid_entry(prbody, "Work Experience (Years)", "e.g., 2.5", 0, 1)
        self.skills_entry = self._grid_entry(prbody, "Skills", "Python, SQL, Django", 1, 0, columnspan=2)
        self.projects_entry = self._grid_entry(prbody, "Projects", "Brief description of relevant projects", 2, 0, columnspan=2)

        # Matching scores
        scores = self._card(
            scroll, "Matching Scores",
            "For each criterion, specify the resume's match level from zero to one hundred."
        )
        scores.pack(fill="x", pady=(0, 14))
        self.criteria_container = ctk.CTkFrame(scores, fg_color="transparent")
        self.criteria_container.pack(fill="x", padx=22, pady=(12, 20))
        self.update_criteria()

        bottom = ctk.CTkFrame(outer, fg_color=COLORS["app_bg"])
        bottom.grid(row=1, column=0, sticky="ew", pady=(12, 0))
        bottom.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            bottom, text="Scores are entered manually and will be saved along with the resume in JSON format.",
            text_color=COLORS["muted"], font=ctk.CTkFont(size=10)
        ).grid(row=0, column=0, sticky="w")
        self._primary_button(bottom, "Save Resume", self.submit_resume).grid(row=0, column=1, sticky="e")

    def _grid_entry(self, parent, label, placeholder, row, column, columnspan=1):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(
            row=row, column=column, columnspan=columnspan,
            sticky="ew", padx=(0, 12) if column == 0 else (12, 0),
            pady=(0, 5)
        )
        self._field_label(frame, label)
        entry = self._entry(frame, placeholder)
        return entry

    def update_criteria(self):
        if self.criteria_container is None or not self.criteria_container.winfo_exists():
            return

        for child in self.criteria_container.winfo_children():
            child.destroy()

        job_id = self.job_options.get(self.selected_job_title.get())
        job = next((item for item in self.data["jobs"] if item["job_id"] == job_id), None)
        if not job:
            return

        self.score_vars = {}
        self.score_value_labels = {}

        for index, criterion in enumerate(job.get("criteria", [])):
            row = ctk.CTkFrame(self.criteria_container, fg_color="#FBFCFE", corner_radius=10)
            row.pack(fill="x", pady=5)
            row.grid_columnconfigure(0, weight=1)

            header = ctk.CTkFrame(row, fg_color="transparent")
            header.grid(row=0, column=0, sticky="ew", padx=14, pady=(11, 0))
            header.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(
                header, text=criterion, text_color=COLORS["text"],
                font=ctk.CTkFont(size=12, weight="bold")
            ).grid(row=0, column=0, sticky="w")

            value_var = ctk.DoubleVar(value=50)
            self.score_vars[criterion] = value_var

            value_label = ctk.CTkLabel(
                header, text="50%", width=52, height=27, corner_radius=7,
                fg_color=COLORS["soft_blue"], text_color=COLORS["primary"],
                font=ctk.CTkFont(size=11, weight="bold")
            )
            value_label.grid(row=0, column=1, sticky="e")
            self.score_value_labels[criterion] = value_label

            slider = ctk.CTkSlider(
                row, from_=0, to=100, number_of_steps=100,
                variable=value_var, height=20,
                progress_color=COLORS["primary"],
                button_color=COLORS["primary"],
                button_hover_color=COLORS["primary_hover"],
                fg_color=COLORS["track"],
                command=lambda value, key=criterion: self._update_score_label(key, value)
            )
            slider.grid(row=1, column=0, sticky="ew", padx=14, pady=(5, 12))

            scale_labels = ctk.CTkFrame(row, fg_color="transparent")
            scale_labels.grid(row=2, column=0, sticky="ew", padx=14, pady=(0, 9))
            ctk.CTkLabel(scale_labels, text="0%", text_color="#9AA5B5",
                         font=ctk.CTkFont(size=9)).pack(side="left")
            ctk.CTkLabel(scale_labels, text="100%", text_color="#9AA5B5",
                         font=ctk.CTkFont(size=9)).pack(side="right")

    def _update_score_label(self, criterion, value):
        rounded = int(round(float(value)))
        self.score_value_labels[criterion].configure(text=f"{rounded}%")

    def submit_resume(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Incomplete Information", "Please enter the candidate's name.")
            return

        experience_text = self.experience_entry.get().strip()
        try:
            experience = float(experience_text) if experience_text else 0.0
            if experience < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Input", "Work experience must be a non-negative number.")
            return

        job_id = self.job_options.get(self.selected_job_title.get())
        job = next((item for item in self.data["jobs"] if item["job_id"] == job_id), None)
        if job is None:
            messagebox.showerror("Error", "The selected job posting was not found.")
            return

        candidate = {
            "candidate_id": make_id(),
            "personal_info": {
                "name": name,
                "email": self.email_entry.get().strip(),
                "phone": self.phone_entry.get().strip(),
                "location": self.location_entry.get().strip()
            },
            "education": self.education_entry.get().strip(),
            "experience_years": experience,
            "skills": [item.strip() for item in self.skills_entry.get().split(",") if item.strip()],
            "projects": self.projects_entry.get().strip(),
            "match_percentages": {
                criterion: int(round(variable.get()))
                for criterion, variable in self.score_vars.items()
            }
        }

        job["candidates"].append(candidate)
        try:
            save_data(self.data)
        except OSError as error:
            job["candidates"].pop()
            messagebox.showerror("Error Saving Data", str(error))
            return

        messagebox.showinfo("Resume Saved", f"Resume for {name} saved successfully.")
        self.show_page("resume")


if __name__ == "__main__":
    app = ResumeMatcherApp()
    app.mainloop()
