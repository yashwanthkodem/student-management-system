try:
    import ipywidgets as widgets  # type: ignore[import-not-found]
except ImportError as exc:
    raise ImportError("ipywidgets is required. Install it with 'pip install ipywidgets'.") from exc

try:
    from IPython.display import display, clear_output  # type: ignore[import-not-found]
except ImportError as exc:
    raise ImportError("IPython is required. Install it with 'pip install ipython'.") from exc

import html

class Student:
    def __init__(self, student_id, name):
        # Securely sanitize inputs to prevent injection attacks or layout breakage
        self.student_id = html.escape(str(student_id).strip())
        self.name = html.escape(str(name).strip())
        self.total_classes = 0
        self.classes_attended = 0

    def mark_attendance(self, present=True):
        self.total_classes += 1
        if present:
            self.classes_attended += 1

    @property
    def percentage(self):
        if self.total_classes == 0:
            return 0.0
        return (self.classes_attended / self.total_classes) * 100


class AttendanceApp:
    def __init__(self):
        self.students = {}
        # Set default authorization password
        self.secure_password = "admin123"
        self.setup_ui()

    def setup_ui(self):
        # Inject Modern Custom CSS for optimized rendering, security-first display, and top-tier graphics
        css_style = """
        <style>
            .app-title { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #1e293b; text-align: center; font-weight: 800; margin-bottom: 25px; letter-spacing: -0.5px; }
            .panel-box { border-radius: 16px; background: #ffffff; box-shadow: 0 10px 25px -5px rgba(0,0,0,0.1), 0 8px 10px -6px rgba(0,0,0,0.1); padding: 20px; margin: 10px; border: 1px solid #f1f5f9; }
            .panel-header { font-family: 'Segoe UI', sans-serif; color: #0f172a; font-size: 18px; font-weight: 700; border-bottom: 3px solid #3b82f6; padding-bottom: 8px; margin-bottom: 20px; display: flex; align-items: center; gap: 8px; }
            .progress-container { width: 100%; background-color: #e2e8f0; border-radius: 9999px; overflow: hidden; height: 12px; margin-top: 4px; box-shadow: inset 0 2px 4px rgba(0,0,0,0.06); }
            .progress-bar { height: 100%; border-radius: 9999px; transition: width 0.4s cubic-bezier(0.4, 0, 0.2, 1); }
            .table-container { width: 100%; border-collapse: separate; border-spacing: 0; margin-top: 20px; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); border: 1px solid #e2e8f0; }
            .table-header { background: linear-gradient(135deg, #1e293b, #0f172a); color: #ffffff; padding: 14px 16px; text-align: left; font-family: 'Segoe UI', sans-serif; font-weight: 600; font-size: 14px; }
            .table-row { background: #ffffff; transition: background-color 0.2s ease; }
            .table-row:hover { background-color: #f8fafc; }
            .table-cell { padding: 14px 16px; font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #334155; border-bottom: 1px solid #f1f5f9; }
            .badge { padding: 4px 12px; border-radius: 9999px; font-size: 11px; font-weight: 700; color: white; display: inline-block; text-transform: uppercase; letter-spacing: 0.5px; }
            .alert-box { padding: 12px 16px; border-radius: 8px; font-weight: 600; font-size: 13px; font-family: sans-serif; margin: 10px 20px; display: flex; align-items: center; gap: 8px; }
        </style>
        """
        display(widgets.HTML(css_style))

        # Create authorization screen container
        self.auth_output = widgets.Output()
        self.dashboard_container = widgets.VBox([])

        display(self.auth_output)
        display(self.dashboard_container)

        self.show_login_screen()

    def show_login_screen(self):
        with self.auth_output:
            clear_output()

            # Login Form widgets
            self.pass_input = widgets.Password(description="Password:", placeholder="Enter authorization key", layout=widgets.Layout(width='300px'))
            self.login_btn = widgets.Button(description="Authorize Access", button_style="primary", icon="lock", layout=widgets.Layout(width='300px', margin='15px 0 0 0'))
            self.login_btn.on_click(self.verify_password)
            self.login_error_msg = widgets.Output()

            login_card = widgets.VBox([
                widgets.HTML("<div class='panel-header'>🔒 Dashboard Security Gate</div>"),
                widgets.HTML("<p style='font-family:sans-serif; color:#64748b; margin-bottom:15px;'>Please enter the system password to authorize changes and view records.</p>"),
                self.pass_input,
                self.login_btn,
                self.login_error_msg
            ], layout=widgets.Layout(width='400px', align_items='center', margin='50px auto'))
            login_card.add_class("panel-box")

            display(login_card)

    def verify_password(self, button):
        with self.login_error_msg:
            clear_output()
            if self.pass_input.value == self.secure_password:
                # Correct password: clear auth screen and build actual dashboard
                with self.auth_output:
                    clear_output()
                self.build_dashboard_layout()
            else:
                display(widgets.HTML("<div class='alert-box' style='background: #fee2e2; color: #991b1b; margin: 10px 0;'>❌ Access Denied: Incorrect Password!</div>"))

    def build_dashboard_layout(self):
        # Header Widget
        self.header = widgets.HTML("<h2 class='app-title'>🛡️ Secure Student Attendance Dashboard ⚡</h2>")

        # Form Fields with secure attributes and premium layout
        self.id_input = widgets.Text(description="Student ID:", placeholder="e.g., S101", layout=widgets.Layout(width='95%'))
        self.name_input = widgets.Text(description="Full Name:", placeholder="e.g., Yashwanth", layout=widgets.Layout(width='95%'))
        self.add_btn = widgets.Button(description="Register Student", button_style="info", icon="plus-circle", layout=widgets.Layout(width='95%', margin='12px 0px'))
        self.add_btn.on_click(self.add_student)

        self.student_select = widgets.Dropdown(description="Select:", options=[], layout=widgets.Layout(width='95%'))
        self.status_select = widgets.ToggleButtons(
            options=['Present', 'Absent'],
            button_style='',
            tooltips=['Mark Student Present', 'Mark Student Absent'],
            style=widgets.ToggleButtonsStyle(button_width='120px')
        )
        self.mark_btn = widgets.Button(description="Mark Attendance", button_style="success", icon="check-circle", layout=widgets.Layout(width='95%', margin='12px 0px'))
        self.mark_btn.on_click(self.mark_attendance)

        # Settings Panel - Password Management
        self.curr_pass = widgets.Password(description="Current:", placeholder="Current Password", layout=widgets.Layout(width='95%'))
        self.new_pass = widgets.Password(description="New:", placeholder="New Password", layout=widgets.Layout(width='95%'))
        self.confirm_pass = widgets.Password(description="Confirm:", placeholder="Confirm New Password", layout=widgets.Layout(width='95%'))
        self.change_pass_btn = widgets.Button(description="Update Password", button_style="warning", icon="key", layout=widgets.Layout(width='95%', margin='12px 0px'))
        self.change_pass_btn.on_click(self.change_password)

        self.output_table = widgets.Output()
        self.output_msg = widgets.Output()

        # Design Cards (Containers)
        add_box = widgets.VBox([
            widgets.HTML("<div class='panel-header'>👤 Secure Registration</div>"),
            self.id_input, self.name_input, self.add_btn
        ], layout=widgets.Layout(width='30%'))
        add_box.add_class("panel-box")

        mark_box = widgets.VBox([
            widgets.HTML("<div class='panel-header'>📅 Attendance Entry</div>"),
            self.student_select,
            widgets.Box([self.status_select], layout=widgets.Layout(justify_content='center', padding='8px 0')),
            self.mark_btn
        ], layout=widgets.Layout(width='30%'))
        mark_box.add_class("panel-box")

        settings_box = widgets.VBox([
            widgets.HTML("<div class='panel-header'>🔑 Admin Settings</div>"),
            self.curr_pass, self.new_pass, self.confirm_pass, self.change_pass_btn
        ], layout=widgets.Layout(width='30%'))
        settings_box.add_class("panel-box")

        # Assemble components inside authorized container
        self.dashboard_container.children = [
            self.header,
            widgets.HBox([add_box, mark_box, settings_box], layout=widgets.Layout(justify_content='center')),
            self.output_msg,
            widgets.HTML("<h3 style='margin-left: 20px; font-family: \'Segoe UI\', sans-serif; color: #0f172a; font-weight:700;'>📈 Live Dynamic Database:</h3>"),
            self.output_table
        ]

        self.update_dashboard()

    def change_password(self, button):
        with self.output_msg:
            clear_output()
            curr_p = self.curr_pass.value
            new_p = self.new_pass.value
            conf_p = self.confirm_pass.value

            if curr_p != self.secure_password:
                display(widgets.HTML("<div class='alert-box' style='background: #fee2e2; color: #991b1b;'>❌ Verification Failed: Current password is incorrect!</div>"))
                return
            if not new_p.strip():
                display(widgets.HTML("<div class='alert-box' style='background: #fee2e2; color: #991b1b;'>❌ Verification Failed: New password cannot be empty!</div>"))
                return
            if new_p != conf_p:
                display(widgets.HTML("<div class='alert-box' style='background: #fee2e2; color: #991b1b;'>❌ Verification Failed: New passwords do not match!</div>"))
                return

            # Apply updated secure password
            self.secure_password = new_p
            self.curr_pass.value = ""
            self.new_pass.value = ""
            self.confirm_pass.value = ""
            display(widgets.HTML("<div class='alert-box' style='background: #d1fae5; color: #065f46;'>✅ Success: Admin password updated securely!</div>"))

    def add_student(self, button):
        with self.output_msg:
            clear_output()
            s_id = self.id_input.value.strip()
            s_name = self.name_input.value.strip()

            # Input Validation & Security Shielding
            if not s_id or not s_name:
                display(widgets.HTML("<div class='alert-box' style='background: #fee2e2; color: #991b1b;'>⚠️ Security Alert: Input fields cannot be blank.</div>"))
                return

            # Prevent HTML or script injection attacks
            safe_id = html.escape(s_id)
            safe_name = html.escape(s_name)

            if safe_id in self.students:
                display(widgets.HTML(f"<div class='alert-box' style='background: #fef3c7; color: #92400e;'>⚠️ System Alert: Student ID [{safe_id}] is already registered.</div>"))
                return

            self.students[safe_id] = Student(safe_id, safe_name)

            self.id_input.value = ""
            self.name_input.value = ""
            self.update_dropdown()
            self.update_dashboard()

    def mark_attendance(self, button):
        with self.output_msg:
            clear_output()
            if not self.students:
                display(widgets.HTML("<div class='alert-box' style='background: #fee2e2; color: #991b1b;'>⚠️ Operational Alert: Database is currently empty! Register a student first.</div>"))
                return

            selected_id = self.student_select.value
            if selected_id not in self.students:
                return

            status = self.status_select.value == "Present"
            student = self.students[selected_id]
            student.mark_attendance(present=status)

            self.update_dashboard()

    def update_dropdown(self):
        self.student_select.options = [(f"{html.unescape(s.name)} ({html.unescape(s.student_id)})", s.student_id) for s in self.students.values()]

    def update_dashboard(self):
        with self.output_table:
            clear_output()
            if not self.students:
                display(widgets.HTML("<p style='margin-left:20px; font-family:\'Segoe UI\',sans-serif; color:#64748b;'>No verified student records available.</p>"))
                return

            # Generate Graphic Dashboard with Progress Bars
            html_table = """
            <table class='table-container'>
                <tr>
                    <th class='table-header' style='width: 15%;'>Student ID</th>
                    <th class='table-header' style='width: 25%;'>Name</th>
                    <th class='table-header' style='width: 20%;'>Present / Total</th>
                    <th class='table-header' style='width: 30%;'>Attendance Rate Graph</th>
                    <th class='table-header' style='width: 10%;'>Status</th>
                </tr>
            """
            for s in self.students.values():
                percentage = s.percentage
                # Dynamic color schemes for enhanced graphics
                if percentage >= 75:
                    color = "#10b981" # Emerald Green
                    status_badge = "<span class='badge' style='background-color:#10b981;'>Excellent</span>"
                elif percentage >= 50:
                    color = "#f59e0b" # Amber Orange
                    status_badge = "<span class='badge' style='background-color:#f59e0b;'>Average</span>"
                else:
                    color = "#ef4444" # Rose Red
                    status_badge = "<span class='badge' style='background-color:#ef4444;'>Critical</span>"

                html_table += f"""
                <tr class='table-row'>
                    <td class='table-cell' style='font-weight:700; color:#64748b;'>{s.student_id}</td>
                    <td class='table-cell' style='font-weight: 600; color:#0f172a;'>{s.name}</td>
                    <td class='table-cell' style='font-weight:500;'>{s.classes_attended} / {s.total_classes}</td>
                    <td class='table-cell'>
                        <div style='display:flex; align-items:center; gap: 12px;'>
                            <span style='width:55px; font-weight:700; color:{color}; font-size:14px;'>{percentage:.1f}%</span>
                            <div style='flex-grow:1;'>
                                <div class='progress-container'>
                                    <div class='progress-bar' style='width:{percentage}%; background-color:{color};'></div>
                                </div>
                            </div>
                        </div>
                    </td>
                    <td class='table-cell'>{status_badge}</td>
                </tr>
                """
            html_table += "</table>"
            display(widgets.HTML(html_table))

# Launch protected application
app = AttendanceApp()