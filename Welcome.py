import dearpygui.dearpygui as dpg


def create_welcome_screen(on_selection_callback):
    with dpg.window(tag="WelcomeWindow", no_title_bar=True, no_scrollbar=True):
        dpg.add_spacer(height=280, tag="v_spacer")

        # Wrapping items in a group makes centering stable and clickable
        with dpg.group(tag="welcome_content_group"):
            t = dpg.add_text("ROVISCOPE", color=(0, 180, 216), tag="logo_text")
            if dpg.does_alias_exist("welcome_title_font"):
                dpg.bind_item_font(t, "welcome_title_font")

            st = dpg.add_text("POST-MISSION 3D VISUALIZATION", color=(100, 100, 100), tag="sub_text")

            dpg.add_spacer(height=80)

            # THE BUTTON: Ensure the callback is passed correctly
            btn = dpg.add_button(label="BEGIN SESSION", width=380, height=60,
                                 tag="begin_btn", callback=on_selection_callback)
            if dpg.does_alias_exist("welcome_btn_font"):
                dpg.bind_item_font(btn, "welcome_btn_font")

            dpg.add_spacer(height=200)
            dpg.add_text("A DRAIN DWELLERS PROJECT", color=(40, 40, 40), tag="footer_text")

    # Pure Black Theme
    with dpg.theme(tag="welcome_theme"):
        with dpg.theme_component(dpg.mvAll):
            dpg.add_theme_color(dpg.mvThemeCol_WindowBg, (0, 0, 0))
            dpg.add_theme_color(dpg.mvThemeCol_Button, (0, 119, 182, 200))
            dpg.add_theme_style(dpg.mvStyleVar_FramePadding, 25, 15)

    dpg.bind_item_theme("WelcomeWindow", "welcome_theme")


def center_welcome_items():
    v_w = dpg.get_viewport_client_width()
    v_h = dpg.get_viewport_client_height()

    # Center Vertically
    dpg.set_item_height("v_spacer", v_h // 3)

    # Center Horizontally by calculating each item's width individually
    items = ["logo_text", "sub_text", "begin_btn", "footer_text"]
    for item in items:
        if dpg.does_item_exist(item):
            size = dpg.get_item_rect_size(item)
            if size[0] > 0:  # Ensure we grab the width from the [w, h] list
                dpg.set_item_indent(item, (v_w - size[0]) // 2)
