import dearpygui.dearpygui as dpg
import WelcomeScreen
import dashboard


def start_dashboard():
    """Hides Welcome and shows Dashboard"""
    if dpg.does_item_exist("WelcomeWindow"):
        dpg.hide_item("WelcomeWindow")
    if dpg.does_item_exist("DashboardWindow"):
        dpg.show_item("DashboardWindow")
        dpg.set_primary_window("DashboardWindow", True)


dpg.create_context()

# --- FONT REGISTRY: The Core of the 'Modern' Look ---
with dpg.font_registry():
    try:
        # Load Eurostile for the Splash (Bold & Wide)
        dpg.add_font("eurostile-bold-extended.otf", 80, tag="welcome_title_font")
        dpg.add_font("eurostile-bold-extended.otf", 18, tag="welcome_sub_font")
        dpg.add_font("eurostile-bold-extended.otf", 22, tag="welcome_btn_font")

        # Load Exo2 for the Dashboard (Modern & Precise)
        dpg.add_font("Exo2-Medium.ttf", 20, tag="dash_font")
        print("All fonts loaded.")
    except Exception as e:
        print(f"Font Error: {e}")

# Create Screens
WelcomeScreen.create_welcome_screen(on_selection_callback=start_dashboard)
dashboard.create_dashboard_screen(on_upload_callback=lambda: print("Opening Explorer..."))

dpg.create_viewport(title='ROVISCOPE GCS', width=1200, height=800)
dpg.setup_dearpygui()
dpg.show_viewport()
dpg.set_primary_window("WelcomeWindow", True)

while dpg.is_dearpygui_running():
    if dpg.is_item_shown("WelcomeWindow"):
        WelcomeScreen.center_welcome_items()
    dpg.render_dearpygui_frame()

dpg.destroy_context()
