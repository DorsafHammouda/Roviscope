import dearpygui.dearpygui as dpg

past_missions = []

def create_dashboard_screen(on_upload_callback):
    # 1. THEME: "Deep Space"
    with dpg.theme(tag="dashboard_theme"):
        with dpg.theme_component(dpg.mvAll):
            dpg.add_theme_color(dpg.mvThemeCol_WindowBg, (10, 10, 12))
            dpg.add_theme_color(dpg.mvThemeCol_ChildBg, (16, 16, 20))
            dpg.add_theme_color(dpg.mvThemeCol_Border, (0, 180, 216, 40))
            dpg.add_theme_style(dpg.mvStyleVar_ChildRounding, 8)
            dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 4)
            dpg.add_theme_style(dpg.mvStyleVar_ItemSpacing, 12, 12)

    with dpg.window(tag="DashboardWindow", show=False, no_title_bar=True):
        # 2. APPLY THE FONT (Exo2-Medium from main.py)
        if dpg.does_alias_exist("dash_font"):
            dpg.bind_item_font("DashboardWindow", "dash_font")

        dpg.bind_item_theme("DashboardWindow", "dashboard_theme")

        # TOP BAR
        with dpg.group(horizontal=True):
            dpg.add_text("ROVISCOPE", color=(0, 180, 216))
            dpg.add_text("| MISSION CONTROL", color=(80, 80, 80))
            dpg.add_spacer(width=750)
            dpg.add_text("v1.0.2", color=(40, 40, 40))

        dpg.add_separator()
        dpg.add_spacer(height=10)

        with dpg.group(horizontal=True):
            # --- LEFT SIDEBAR ---
            with dpg.child_window(width=300, border=True):
                dpg.add_text("DATA INPUT", color=(0, 180, 216))
                dpg.add_button(label="UPLOAD NEW MISSION LOGS", width=-1, height=40, callback=on_upload_callback)

                dpg.add_spacer(height=20)
                dpg.add_text("PAST EXPEDITIONS", color=(0, 180, 216))

                items = past_missions if past_missions else ["No mission data found"]
                dpg.add_combo(items=items, default_value=items[0], width=-1)

                dpg.add_spacer(height=20)
                dpg.add_button(label="INITIALIZE 3D VIEW", width=-1, height=45)

            # --- MAIN VIEWPORT ---
            with dpg.child_window(width=-1, border=True, tag="ViewportContainer"):
                with dpg.group(tag="EmptyState"):
                    dpg.add_spacer(height=280)
                    with dpg.group(horizontal=True):
                        dpg.add_spacer(width=220)
                        with dpg.group():
                            dpg.add_text("NO DATA SELECTED", color=(100, 100, 100))
                            dpg.add_text("Please upload Lidar logs to begin reconstruction", color=(50, 50, 50))
                            dpg.add_spacer(height=10)
                            dpg.add_button(label="QUICK UPLOAD", width=200, callback=on_upload_callback)
